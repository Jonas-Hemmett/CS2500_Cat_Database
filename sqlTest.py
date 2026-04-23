import sqlite3
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
DB_PATH = "catDatabase"


def get_db():
    conn = sqlite3.connect(DB_PATH + ".db")
    return conn


# searchIn = input("Name: ")
# cur.execute("SELECT Cats.name FROM Owners JOIN CatsOwners ON Owners.owner_id = CatsOwners.owner_id JOIN CATS ON CatsOwners.cat_id = Cats.cat_id WHERE Owners.name = ? UNION SELECT Cats.name FROM Cats WHERE Cats.name = ?;", (searchIn, searchIn))
# results = cur.fetchall()

# for result in results:
#     print(result[0])

# cur.execute("SELECT Cats.name, Cats.weight FROM Cats;")
# results = cur.fetchall()


def selectCat():
    onlyID = False
    
    cat = None
    while True:
        if onlyID:
            print("Enter the cat's ID or 0 to exit")
        else:
            print("Enter the owner's name, cat's name, cat's ID, or 0 to exit")
        choice = input("=> ")

        if choice == '0':
            return 
        try:
            choice = int(choice)
        except:
            cur.execute("SELECT Cats.name, Cats.cat_id FROM Owners JOIN CatsOwners ON Owners.owner_id = CatsOwners.owner_id JOIN CATS ON CatsOwners.cat_id = Cats.cat_id WHERE Owners.name = ? UNION SELECT Cats.name, Cats.cat_id FROM Cats WHERE Cats.name = ?;", (choice, choice))
            results = cur.fetchall()
            if results:
                for result in results:
                    print(f"{result[0]}, ID: {result[1]}")
                
                onlyID = True
            else:
                print("No cats found")
                onlyID = False
        else:
            onlyID = False
            cur.execute("SELECT Cats.name, Cats.cat_id FROM Cats WHERE Cats.cat_id = ?;", (choice,))
            cat = cur.fetchone()
            if cat:
                break
    print(cat)


    
"""
Shows statistics and graphs based on the weight and diet.
"""
def viewStats():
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

    graph_height = 5
    for attribute in cats_data:
        if max(cats_data[attribute]) > graph_height:
            graph_height = max(cats_data[attribute])

    print(f"The average weight of a cat is {sum(cats_data['Weight']) / len(cats_data['Weight']):.2f} pounds.")
    df = pd.DataFrame(cats_data)
    print(f"The average number of meals eaten at the daycare is {sum(cats_data['Number of Meals']) / len(cats_data['Number of Meals']):.2f}.")
    df = pd.DataFrame(cats_data)
    correlation = df['Weight'].corr(df['Number of Meals'])
    
    print(f"The correlation between a cat's weight and the number of meals they've eaten at the daycare is {correlation:.2f}.")

    # I used this to create the grouped bar chart: https://matplotlib.org/stable/gallery/lines_bars_and_markers/barchart.html.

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
    ax.set_title("Cat's Weight in Pounds and Number of Meals")
    ax.set_xticks(x + width, cats)
    ax.legend(loc='upper left', ncols=2)


    ax.set_ylim(0, graph_height + 5)

    plt.show()

    # End of bar chart.



if __name__ == "__main__":
    conn = get_db()
    cur = conn.cursor()

    selectCat()
    # viewStats()

