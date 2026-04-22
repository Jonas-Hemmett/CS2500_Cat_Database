import sqlite3
import matplotlib.pyplot as plt
import numpy as np
DB_PATH = "catDatabase"


def get_db():
    conn = sqlite3.connect(DB_PATH + ".db")
    return conn

conn = get_db()

cur = conn.cursor()
# searchIn = input("Name: ")
# cur.execute("SELECT Cats.name FROM Owners JOIN CatsOwners ON Owners.owner_id = CatsOwners.owner_id JOIN CATS ON CatsOwners.cat_id = Cats.cat_id WHERE Owners.name = ? UNION SELECT Cats.name FROM Cats WHERE Cats.name = ?;", (searchIn, searchIn))
# results = cur.fetchall()

# for result in results:
#     print(result[0])

# cur.execute("SELECT Cats.name, Cats.weight FROM Cats;")
# results = cur.fetchall()

# keys = []
# values = []

# for result in results:
#     if result[1] != 0:
#         keys.append(result[0])
#         values.append(result[1])

# plt.bar(keys, values)
# plt.show()




cur.execute("SELECT Cats.name, Cats.weight, COUNT(CatsFoods.date) as num_meals FROM Cats LEFT JOIN CatsFoods ON Cats.cat_id = CatsFoods.cat_id GROUP BY Cats.cat_id;")
results = cur.fetchall()
cats = []
cats_data = {
    'Weight': [],
    'Number of Meals': []
}

for result in results:
    if result[1] != 0:
        cats.append(result[0])
        cats_data['Weight'].append(result[1])
        cats_data['Number of Meals'].append(result[2])

x = np.arange(len(cats))  # the label locations
width = 0.25  # the width of the bars
multiplier = 0

fig, ax = plt.subplots(layout='constrained')

for attribute, measurement in cats_data.items():
    offset = width * multiplier
    rects = ax.bar(x + offset, measurement, width, label=attribute)
    ax.bar_label(rects, padding=3)
    multiplier += 1

# Add some text for labels, title and custom x-axis tick labels, etc.
ax.set_ylabel('Length (mm)')
ax.set_title('Penguin attributes by species')
ax.set_xticks(x + width, cats)
ax.legend(loc='upper left', ncols=3)
graph_height = 5
for attribute in cats_data:
    if max(cats_data[attribute]) > graph_height:
        graph_height = max(cats_data[attribute])

ax.set_ylim(0, graph_height + 5)

plt.show()

# TODO https://matplotlib.org/stable/gallery/lines_bars_and_markers/barchart.html
# species = ("Adelie", "Chinstrap", "Gentoo")
# penguin_means = {
#     'Bill Depth': (18.35, 18.43, 14.98),
#     'Bill Length': (38.79, 48.83, 47.50)
# }

# x = np.arange(len(species))  # the label locations
# width = 0.25  # the width of the bars
# multiplier = 0

# fig, ax = plt.subplots(layout='constrained')

# for attribute, measurement in penguin_means.items():
#     offset = width * multiplier
#     rects = ax.bar(x + offset, measurement, width, label=attribute)
#     ax.bar_label(rects, padding=3)
#     multiplier += 1

# # Add some text for labels, title and custom x-axis tick labels, etc.
# ax.set_ylabel('Length (mm)')
# ax.set_title('Penguin attributes by species')
# ax.set_xticks(x + width, species)
# ax.legend(loc='upper left', ncols=3)
# ax.set_ylim(0, 250)

# plt.show()