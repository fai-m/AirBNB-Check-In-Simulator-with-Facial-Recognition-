import sqlite3
# Used for communicating with sqlite3 to create the database

#Initialising a connection with sqlite3 and creating the databases needed
def initialise_database():
    conn = sqlite3.connect("bookings.db")
    cursor = conn.cursor()

    # Creating the bookings table with all needed columns
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            dob TEXT NOT NULL,
            booking_reference TEXT NOT NULL UNIQUE,
            checked_in BOOLEAN NOT NULL DEFAULT 0,
            face_embedding BLOB
        )
    ''')
    conn.commit()

    # Validating if the database already exists, adding extra columns if needed
    cursor.execute("PRAGMA table_info(bookings)")
    columns = [col[1] for col in cursor.fetchall()]
    if "checked_in" not in columns:
        cursor.execute("ALTER TABLE bookings ADD COLUMN checked_in BOOLEAN NOT NULL DEFAULT 0")
        conn.commit()
    if "face_embedding" not in columns:
        cursor.execute("ALTER TABLE bookings ADD COLUMN face_embedding BLOB")
        conn.commit()

    # Creating the 'checkin_logs' table to log when a user checks in
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS checkin_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            booking_id INTEGER NOT NULL,
            checkin_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (booking_id) REFERENCES bookings (id) ON DELETE CASCADE
        )
    ''')
    conn.commit()

    conn.close()
