CREATE DATABASE IF NOT EXISTS crop_advisory_db;
USE crop_advisory_db;

CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password VARCHAR(200) NOT NULL,
    role VARCHAR(20) DEFAULT 'farmer',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE farmer_profiles (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    full_name VARCHAR(100) NOT NULL,
    phone VARCHAR(15),
    location VARCHAR(100),
    state VARCHAR(50),
    district VARCHAR(50),
    land_size FLOAT,
    soil_type VARCHAR(50),
    language_preference VARCHAR(20) DEFAULT 'english',
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

CREATE TABLE crops (
    id INT PRIMARY KEY AUTO_INCREMENT,
    farmer_id INT NOT NULL,
    crop_name VARCHAR(100) NOT NULL,
    season VARCHAR(50),
    area FLOAT,
    sowing_date DATE,
    expected_harvest DATE,
    status VARCHAR(20) DEFAULT 'active',
    FOREIGN KEY (farmer_id) REFERENCES farmer_profiles(id) ON DELETE CASCADE
);

CREATE TABLE advisories (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(200) NOT NULL,
    content TEXT NOT NULL,
    category VARCHAR(50),
    crop_type VARCHAR(100),
    language VARCHAR(20) DEFAULT 'english',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE disease_detections (
    id INT PRIMARY KEY AUTO_INCREMENT,
    farmer_id INT,
    image_path VARCHAR(200),
    disease_name VARCHAR(100),
    confidence FLOAT,
    recommendations TEXT,
    detected_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (farmer_id) REFERENCES farmer_profiles(id) ON DELETE SET NULL
);

CREATE TABLE market_prices (
    id INT PRIMARY KEY AUTO_INCREMENT,
    crop_name VARCHAR(100) NOT NULL,
    state VARCHAR(50),
    market VARCHAR(100),
    min_price FLOAT,
    max_price FLOAT,
    modal_price FLOAT,
    date DATE DEFAULT (CURRENT_DATE)
);
