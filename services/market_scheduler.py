"""
Market Price Scheduler  —  Semi-Live Daily Caching System
----------------------------------------------------------
Flow:
  AGMARKNET API / Simulation
        ↓  (once per day at 06:00 AM)
  Background APScheduler Job
        ↓
  Store in SQLite DB  (MarketPrice table)
        ↓
  Route reads from DB   ←  fast, no API calls
        ↓
  Template shows "Last Updated: 27 Feb 2026 – 08:00 AM"

On first startup, any state with no cached data is bootstrapped immediately.
Subsequent refreshes happen every day at 06:00 AM automatically.
"""
import atexit
from datetime import datetime, timedelta


# ── helpers ───────────────────────────────────────────────────────────────────

def _is_stale(state: str) -> bool:
    """Returns True if DB data for this state is older than 23 h or missing.
    Must be called from within an active app context."""
    from models import MarketFetchLog
    log = MarketFetchLog.query.filter_by(state=state).first()
    if not log:
        return True
    return datetime.utcnow() - log.last_fetched > timedelta(hours=23)


def _do_fetch(state: str) -> int:
    """
    Fetch prices for *state* and write to DB.
    Priority:
      1. Global in-memory cache (populated by background thread) — instant
      2. Direct blocking AGMARKNET page fetch — ~20-25 s, first time only
      3. Date-seeded simulation — always available as last resort
    Must be called from within an active app context.
    """
    from models import db, MarketPrice, MarketFetchLog
    from services.market_service import (
        MarketPriceService, _global_cache, _global_lock, CACHE_TTL_H,
        _API_STATE_ALIASES
    )
    from datetime import timedelta

    svc = MarketPriceService()

    # 1. Check global in-memory cache (background thread may have filled it)
    records = []
    with _global_lock:
        gc = _global_cache.get('fetched_at')
        if gc and (datetime.utcnow() - gc) < timedelta(hours=CACHE_TTL_H):
            records = list(_global_cache.get('by_state', {}).get(state, []))
            if records:
                print(f'[Scheduler] Using global cache for {state}: {len(records)} live records')

    # 2. Global cache empty / stale — do a direct blocking multi-page fetch
    #    (no state filter — state filter causes timeout on data.gov.in)
    if not records:
        print(f'[Scheduler] Cache miss for {state}, running blocking page fetch…')
        all_pages = []
        for off in [0, 500, 1000, 1500, 2000]:
            page = svc._fetch_page(off)
            all_pages.extend(page)
            if page:
                # Build/update global cache with whatever we got
                with _global_lock:
                    by_state = _global_cache.get('by_state', {})
                    for r in page:
                        s = r.get('state', '')
                        by_state.setdefault(s, []).append(r)
                    _global_cache['by_state']   = by_state
                    _global_cache['fetched_at'] = datetime.utcnow()
                # Check if we have data for our target state now
                target_records = [r for r in all_pages
                                  if r.get('state', '').lower() == state.lower()
                                  or _API_STATE_ALIASES.get(r.get('state',''), '') == state]
                if target_records:
                    records = target_records
                    print(f'[Scheduler] Live: {len(records)} records for {state} at offset={off}')
                    break   # found our state — stop paging

    # 3. Fall back to simulation if we still have nothing
    if not records:
        print(f'[Scheduler] No live data found for {state} — using simulation')
        records = svc._get_simulated(state)

    if not records:
        return 0

    # Write to DB
    MarketPrice.query.filter_by(state=state).delete(synchronize_session=False)
    for r in records:
        db.session.add(MarketPrice(
            crop        = r.get('crop', ''),
            variety     = r.get('variety', ''),
            grade       = r.get('grade', 'FAQ'),
            state       = r.get('state', state),
            district    = r.get('district', ''),
            market      = r.get('market', ''),
            min_price   = float(r.get('min_price', 0) or 0),
            max_price   = float(r.get('max_price', 0) or 0),
            modal_price = float(r.get('modal_price', 0) or 0),
            unit        = r.get('unit', 'Quintal'),
            date        = str(r.get('date', '')),
            data_source = r.get('data_source', 'AGMARKNET — Govt. of India'),
            is_live     = bool(r.get('is_live', False)),
            fetched_at  = datetime.utcnow(),
        ))

    src = 'live' if records[0].get('is_live') else 'simulated'
    log = MarketFetchLog.query.filter_by(state=state).first()
    if log:
        log.last_fetched = datetime.utcnow()
        log.record_count = len(records)
        log.source       = src
    else:
        db.session.add(MarketFetchLog(
            state        = state,
            last_fetched = datetime.utcnow(),
            record_count = len(records),
            source       = src,
        ))

    db.session.commit()
    print(f'[Scheduler] Stored {len(records)} records for {state} ({src})')
    return len(records)



# ── core fetch + store ────────────────────────────────────────────────────────

def fetch_and_store_state(app, state: str, force: bool = False):
    """
    Fetch market prices for *state* and persist to DB.
    Creates its own app context — use ONLY from background threads / scheduler.
    For in-request use, call _do_fetch(state) directly (no nested context).
    """
    with app.app_context():
        if not force and not _is_stale(state):
            return
        print(f"[Scheduler] Fetching market prices for {state}…")
        try:
            _do_fetch(state)
        except Exception as exc:
            print(f"[Scheduler] Error fetching {state}: {exc}")


# ── daily batch job ───────────────────────────────────────────────────────────

def run_daily_fetch(app):
    """Refresh ALL known states. Called by APScheduler every day at 06:00 AM."""
    from services.market_service import STATE_MARKETS
    print(f"[Scheduler] ── Daily market fetch started at {datetime.utcnow():%Y-%m-%d %H:%M} UTC ──")
    for state in STATE_MARKETS.keys():
        try:
            fetch_and_store_state(app, state, force=True)
        except Exception as exc:
            print(f"[Scheduler] Error for {state}: {exc}")
    print("[Scheduler] ── Daily fetch complete ──")


# ── bootstrap (first-run) ─────────────────────────────────────────────────────

def _bootstrap(app):
    """On app startup, fetch any state that has never been cached before."""
    from services.market_service import STATE_MARKETS
    with app.app_context():
        missing = [s for s in STATE_MARKETS.keys() if _is_stale(s)]
    if not missing:
        print("[Scheduler] All states already cached — no bootstrap needed.")
        return
    print(f"[Scheduler] Bootstrap: fetching {len(missing)} uncached states…")
    for state in missing:
        try:
            fetch_and_store_state(app, state)
        except Exception as exc:
            print(f"[Scheduler] Bootstrap error for {state}: {exc}")
    print("[Scheduler] Bootstrap complete.")


# ── init (called once from app.py) ───────────────────────────────────────────

def init_scheduler(app):
    """
    Start APScheduler with a daily 06:00 AM job.
    Also bootstraps states with no cached data in a background thread.
    """
    from apscheduler.schedulers.background import BackgroundScheduler
    import threading

    scheduler = BackgroundScheduler(daemon=True, timezone='Asia/Kolkata')
    scheduler.add_job(
        func           = run_daily_fetch,
        args           = [app],
        trigger        = 'cron',
        hour           = 6,
        minute         = 0,
        id             = 'daily_market_fetch',
        replace_existing = True,
    )
    scheduler.start()
    atexit.register(lambda: scheduler.shutdown(wait=False))
    print("[Scheduler] APScheduler started — daily market fetch at 06:00 AM IST")

    # Run bootstrap in a background thread so the app starts immediately
    t = threading.Thread(target=_bootstrap, args=[app], daemon=True)
    t.start()
