import sqlite3
DB_PATH = "catDatabase"


def get_db():
    conn = sqlite3.connect(DB_PATH + ".db")
    return conn

conn = get_db()

cur = conn.cursor()
while True:
    searchIn = input("Name: ")
    cur.execute("SELECT Cats.name FROM Owners JOIN CatsOwners ON Owners.owner_id = CatsOwners.owner_id JOIN CATS ON CatsOwners.cat_id = Cats.cat_id WHERE Owners.name = ? UNION SELECT Cats.name FROM Cats WHERE Cats.name = ?;", (searchIn, searchIn))
    results = cur.fetchall()

    for result in results:
        print(result[0])
