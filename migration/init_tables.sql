CREATE TABLE IF NOT EXISTS espace_type (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(30) NOT NULL
);

CREATE TABLE IF NOT EXISTS espace (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(50) NOT NULL,
    description VARCHAR(255),
    capacity INTEGER NOT NULL,
    location VARCHAR(100),
    available BOOLEAN DEFAULT TRUE,
    price_per_hour DECIMAL(10, 2) NOT NULL,
    espace_type_id INTEGER REFERENCES espace_type(id)
);

CREATE TABLE IF NOT EXISTS client (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(50) NOT NULL,
    surname VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(10) NOT NULL,
    address VARCHAR(255) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS payment_type (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    type VARCHAR(30) NOT NULL
);

CREATE TABLE IF NOT EXISTS reservation_status (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    status VARCHAR(20) NOT NULL
);

CREATE TABLE IF NOT EXISTS reservation (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp_start DATETIME NOT NULL,
    timestamp_end DATETIME NOT NULL,
    status_payment BOOLEAN DEFAULT FALSE,
    size_group INTEGER NOT NULL,
    client_id INTEGER REFERENCES client(id) ON DELETE CASCADE,
    espace_id INTEGER REFERENCES espace(id) ON DELETE CASCADE,
    payment_type_id INTEGER REFERENCES payment_type(id)
);