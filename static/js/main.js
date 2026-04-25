/**
 * KrishiMitra – main.js
 * Global UX enhancements: scroll-reveal, form polish, active nav, etc.
 */
(function () {
    'use strict';

    // ── 1. Scroll-reveal for .reveal elements ──
    const revealObserver = new IntersectionObserver(entries => {
        entries.forEach(e => {
            if (e.isIntersecting) {
                e.target.classList.add('visible');
                revealObserver.unobserve(e.target);
            }
        });
    }, { threshold: 0.08 });

    function initReveal() {
        document.querySelectorAll('.card, .feat-card, .testi-card, .stat-item').forEach((el, i) => {
            if (!el.classList.contains('reveal')) {
                el.classList.add('reveal');
                el.style.transitionDelay = Math.min(i * 35, 250) + 'ms';
            }
            revealObserver.observe(el);
        });
    }

    // ── 2. Input label float + live validation ──
    function initFormPolish() {
        // Apply floating focus ring on all inputs that aren't already styled
        document.querySelectorAll('input:not(.auth-input):not(.field-input), textarea:not(#msgInput), select:not(#languageSelect):not(.lang-select)').forEach(el => {
            el.addEventListener('focus', () => el.style.outline = 'none');
        });

        // Phone number auto-format (10 digits only)
        document.querySelectorAll('input[name="phone"]').forEach(el => {
            el.addEventListener('input', () => {
                el.value = el.value.replace(/\D/g, '').slice(0, 10);
            });
        });
    }

    // ── 3. Mark active sidebar link ──
    function initActiveNav() {
        const path = window.location.pathname;
        document.querySelectorAll('.sidebar .nav-link, .dropdown-menu .dropdown-item').forEach(link => {
            try {
                const href = new URL(link.href).pathname;
                if (href === path || (href.length > 1 && path.startsWith(href))) {
                    link.classList.add('active');
                }
            } catch (_) {}
        });
    }

    // ── 4. Auto-dismiss alerts after 5s ──
    function initAlerts() {
        document.querySelectorAll('.alert').forEach(alert => {
            setTimeout(() => {
                alert.style.transition = 'opacity 0.5s';
                alert.style.opacity = '0';
                setTimeout(() => alert.remove(), 500);
            }, 5000);
        });
    }

    // ── 5. Table row hover ripple ──
    function initTableRipple() {
        document.querySelectorAll('.table tbody tr').forEach(row => {
            row.style.cursor = 'default';
        });
    }

    // ── 6. Btn loading state on form submit ──
    function initFormSubmitFeedback() {
        document.querySelectorAll('form:not(#regForm):not(#loginForm)').forEach(form => {
            form.addEventListener('submit', () => {
                const btn = form.querySelector('[type="submit"]:not([data-no-load])');
                if (btn && !btn.disabled) {
                    btn.dataset.origText = btn.innerHTML;
                    btn.innerHTML = '<i class="fas fa-circle-notch fa-spin"></i> Please wait…';
                    btn.disabled = true;
                    // Re-enable after 10s as safety valve
                    setTimeout(() => {
                        btn.disabled = false;
                        btn.innerHTML = btn.dataset.origText || btn.innerHTML;
                    }, 10000);
                }
            });
        });
    }

    // ── 7. Smooth scroll for anchor links ──
    document.querySelectorAll('a[href^="#"]').forEach(a => {
        a.addEventListener('click', e => {
            const target = document.querySelector(a.getAttribute('href'));
            if (target) { e.preventDefault(); target.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
        });
    });

    // ── 8. Image upload previews ──
    document.querySelectorAll('input[type="file"][accept*="image"]').forEach(input => {
        input.addEventListener('change', () => {
            const file = input.files[0];
            if (!file) return;
            const previewId = input.dataset.preview;
            const preview = previewId ? document.getElementById(previewId) : input.parentElement.querySelector('img.file-preview');
            if (preview) {
                const reader = new FileReader();
                reader.onload = e => { preview.src = e.target.result; preview.style.display = 'block'; };
                reader.readAsDataURL(file);
            }
        });
    });

    // ── 9. Pulse animation for online indicators ──
    const styleTag = document.createElement('style');
    styleTag.textContent = `
        @keyframes pulse { 0%,100%{ box-shadow:0 0 0 0 rgba(82,224,156,0.4); } 60%{ box-shadow:0 0 0 7px rgba(82,224,156,0); } }
        .online-dot { animation: pulse 2s infinite; }
    `;
    document.head.appendChild(styleTag);

    // ── Init all ──
    document.addEventListener('DOMContentLoaded', () => {
        initReveal();
        initFormPolish();
        initActiveNav();
        initAlerts();
        initTableRipple();
        initFormSubmitFeedback();
    });

})();
