CREATE TABLE USERS(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT,
    created_at TEXT
);

CREATE TABLE request_logs(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    timestamp TEXT, 
    FOREIGN KEY (user_id) REFERENCES USERS(id)
);