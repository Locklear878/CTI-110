# Locklear, Chelsea
# DHW1
# CTI 110
# 11/19/26
# Database 

import sqlite3

# Connect to SQLite database file (creates file if it doesn't exist)
conn = sqlite3.connect("signup_hw.db")
cursor = conn.cursor()

# Drop table so script can be re-run cleanly in class
cursor.execute("DROP TABLE IF EXISTS users")

# STUDENT CODE GOES IN THIS SECTION ONLY!!!
#--------------------------------------------------------------------------------------
# STEP 1: Create users table
# TO DO: Create a table called users with fields
# user_id, first_name, last_name, email, username, password_hash, signup_date, country, age
# I have started the table for you with the primary key 'user_id'
# NOTE: SQLite assigns user_id for you. You do not insert a value for it.
# NOTE: Do not put a comma after the LAST column in the table. A trailing comma is a syntax error.
cursor.execute("""
CREATE TABLE users (
    user_id INTEGER PRIMARY KEY,
    first_name TEXT,
    last_name TEXT,
    email TEXT,
    username TEXT,
    password_hash TEXT,
    signup_date DATE,
    country TEXT,
    age INTEGER
)""")

# STEP 2: Insert sample fake users
# TO DO: Create a list called users that will store all 10 of your fake users information.
# I have started it for you
# Each user has 8 values, in this order (user_id is NOT included):
# first_name, last_name, email, username, password_hash, signup_date, country, age

users = [
        ('Naruto', 'Uzamaki', 'ramen@example.com', 'naruto_u', 'LoveRamen1', '2026-06-01', 'JAPAN', 16),
         ('Edward', 'Elric', 'ed.elric@amestris.gov', 'FullmetalAlchemist', '$2b$12$8K1p', '2022-02-03', 'Germany', 16),
         ('Spike', 'Spiegel', 'spike@bebop.space','SpaceCowboy98', '$2b$12$LQv3c', '2021-11-19', 'Mars', 27),
         ('Mikasa', 'Ackerman', 'm.ackerman@paradis.org', 'ScarfProtector','$2b$12$92IXUNp','2023-02-10', 'Germany', 19),
         ('Monkey', 'Luffy', 'luffy@thousand-sunny.sea', 'PireateKingMeat', '$2b$12$V52h3G7/','2020-05-05', 'Brazil', 19),
         ('Levi', 'Ackerman', 'levi.clean@surveycorps.com', 'CleanFreakCaptain', 'B2vC5xZ7qW1eR3yUi', '2021-12-25', 'France', 34),
         ('Eren', 'Yeager', 'eren.yeager@shiganshina.net', 'FreedomSeeker', '7M4n1B8vC2xZ', '2023-02-28', 'Germany',19),
         ('Light', 'Yagami', 'l.yagmai@taskforce.jp', 'KiraJustice', '1Q2w3E4r5T6', '2022-02-28', 'Japan', 18),
         ('Lelouch', 'ViBritannia', 'zero@blacknights.org', 'GeassCommander', '6Z7x8C9v0B1n2M3a4S5dFg', '2021-12-05', 'United Kingdom', 18),
         ('Goku', 'Son', 'son.goku@capesulecorp.ip', 'SaiyanWarrior', '3A8f9K2mN5pQ7rT1vX4zYb', '2020-04-16', 'Japan', 18),
]


#------------------------------------------------------------------------------------
# DO NOT CODE PASS HERE!!!
# STEP 3: Run the python script! Once your done creating your table and adding in the user information
# You should run the program and it will create your database called signup_hw.db.
# You can then view it in your terminal and you can upload the .db file to a database viewer thats provided on Canvas.

cursor.executemany("""
INSERT INTO users (
    first_name, last_name, email, username, password_hash,
    signup_date, country, age
) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
""", users)

conn.commit()
conn.close()

print("✅ signup_hw.db created with users table and sample data.")

print()

conn = sqlite3.connect("signup_hw.db")
cur = conn.cursor()
for row in cur.execute("SELECT * FROM users LIMIT 10"):
    print(row)
conn.close()