import sqlite3
import matplotlib.pyplot as plt
DB_PATH = "catDatabase"


def get_db():
    conn = sqlite3.connect(DB_PATH + ".db")
    return conn

conn = get_db()

cur = conn.cursor()
searchIn = input("Name: ")
cur.execute("SELECT Cats.name FROM Owners JOIN CatsOwners ON Owners.owner_id = CatsOwners.owner_id JOIN CATS ON CatsOwners.cat_id = Cats.cat_id WHERE Owners.name = ? UNION SELECT Cats.name FROM Cats WHERE Cats.name = ?;", (searchIn, searchIn))
results = cur.fetchall()

for result in results:
    print(result[0])

cur.execute("SELECT Cats.name, Cats.weight FROM Cats;")
results = cur.fetchall()

keys = []
values = []

for result in results:
    if result[1] != 0:
        keys.append(result[0])
        values.append(result[1])

plt.bar(keys, values)
plt.show()

# TODO https://matplotlib.org/stable/gallery/lines_bars_and_markers/barchart.html