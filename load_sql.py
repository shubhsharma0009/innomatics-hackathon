import sqlite3

# Create / Open database
conn = sqlite3.connect("restaurants.db")

# Open SQL file
with open("restaurants.sql", "r", encoding="utf-8") as file:
    sql_script = file.read()

# Run SQL script
conn.executescript(sql_script)

conn.commit()
conn.close()

print("SQL file imported successfully!")
