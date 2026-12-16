import sqlite3

DB_NAME = 'erp_database.db'

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute(''' 
        CREATE TABLE IF NOT EXISTS Users (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Username TEXT NOT NULL,
            Password TEXT NOT NULL
        );
    ''')

    cursor.execute(''' 
        CREATE TABLE IF NOT EXISTS Customers (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Name TEXT NOT NULL,
            Email TEXT NOT NULL,
            Phone TEXT NOT NULL,
            Address TEXT NOT NULL,
            ActiveOrders INTEGER NOT NULL,
            TotalBill REAL NOT NULL,
            Receivables REAL NOT NULL
        );
    ''')

    cursor.execute(''' 
        CREATE TABLE IF NOT EXISTS Vendors (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Name TEXT NOT NULL,
            Email TEXT NOT NULL,
            Phone TEXT NOT NULL,
            Address TEXT NOT NULL,
            ActiveOrders INTEGER NOT NULL,
            TotalBill REAL NOT NULL,
            Payables REAL NOT NULL
        );
    ''')

    cursor.execute(''' 
        CREATE TABLE IF NOT EXISTS Orders (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Date TEXT NOT NULL,
            Time TEXT NOT NULL,
            Status TEXT NOT NULL,
            Name TEXT NOT NULL,
            Amount REAL NOT NULL,
            Requirement1 TEXT NOT NULL,
            Requirement2 TEXT NOT NULL,
            Requirement3 TEXT NOT NULL,
            Requirement4 TEXT NOT NULL,
            Requirement5 TEXT NOT NULL,
            FOREIGN KEY (Name) REFERENCES Customers(Name) ON DELETE CASCADE
        );
    ''')

    conn.commit()
    conn.close()

init_db()
