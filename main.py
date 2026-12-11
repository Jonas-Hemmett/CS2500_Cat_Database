import sqlite3
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from datetime import datetime
from shopping_list import getList
from time import sleep
SHORT_PAWS = 0.15
DB_PATH = "catDatabase"

# Enabling debug mode prevents changes to the database and prints function returns.
TESTING_MODE = False

"""
Opens the database
returns: Connection to database
"""
def get_db():
    conn = sqlite3.connect(DB_PATH + ".db")
    return conn


"""
Selects a cat based on owner's name, cat's name, or cat's ID.
Returns: cat data.
"""
def selectCatMenu():
    onlyID = False
    
    cat = None
    while not cat:
        if onlyID:
            print("Enter the cat's ID")
        else:
            print("Enter the owner's name, cat's name, cat's ID, or 0 to exit")
        choice = input("=> ")
        sleep(SHORT_PAWS)

        if choice == '0':
            return
        try:
            choice = int(choice)
        except:
            cur.execute("SELECT Cats.cat_id, Cats.name, Cats.birthdate, Cats.color, Cats.breed, Cats.weight FROM Owners JOIN CatsOwners ON Owners.owner_id = CatsOwners.owner_id JOIN CATS ON CatsOwners.cat_id = Cats.cat_id WHERE Owners.name = ? UNION SELECT * FROM Cats WHERE Cats.name = ?;", (choice, choice))
            results = cur.fetchall()

            if len(results) > 1:
                
                #If there are multiple cats with the same name or multiple cats under the same owner, the user will need to specify the cat based on the ID.
                onlyID = True
                for result in results:
                    print(f"{result[1]}, ({result[0]})")
            elif results:
                onlyID = False
                cat = results[0]
            else:
                onlyID = False
                print("Cat not found!")

        else:
            onlyID = False
            cur.execute("SELECT * FROM Cats WHERE Cats.cat_id = ?;", (choice,))
            cat = cur.fetchone()

            if not cat:
                print("Cat not found!")

    return cat 

"""
Menu for creating a new cat.
Returns: cat created and their owner.
"""
def addCatMenu():
    cat_id = None
    name = None
    birthdate = None
    color = None
    breed = None
    weight = None
    owner = None

    while True:
        print("Enter the cat's name")
        choice = input("=> ")

        if choice.replace("-", "").replace("'", "").replace(" ", "").isalpha() and len(choice) <= 20:
            break
        else:
            print("Invalid input!")
    name = choice

    while True:
        print("Enter the cat's birthdate, or 0 to skip")
        choice = input("=> ")
        sleep(SHORT_PAWS)
        
        if choice == '0':
            break
        try:
            if datetime.strptime(choice.strip(), "%m/%d/%Y") <= datetime.today():
                break
            else:
                print("Invalid input!")
        except:
            print("Invalid input!")

    if choice and choice != '0':
        birthdate = choice


    while True:
        print("Enter the cat's color, or 0 to skip")
        choice = input("=> ")
        sleep(SHORT_PAWS)

        if choice == '0':
            break
        elif choice.replace("-", "").replace("'", "").replace(" ", "").isalpha() and len(choice) <= 20:
            break
        else:
            print("Invalid input!")
    if choice and choice != '0':
        color = choice

    while True:
        print("Enter the cat's breed, or 0 to skip")
        choice = input("=> ")
        sleep(SHORT_PAWS)

        if choice == '0':
            break
        elif choice.replace("-", "").replace("'", "").replace(" ", "").isalpha() and len(choice) <= 20:
            break
        else:
            print("Invalid input!")

    if choice and choice != '0':
        breed = choice

    while True:
        print("Enter the cat's weight, or 0 to skip")
        choice = input("=> ")
        sleep(SHORT_PAWS)
        if choice == '0':
            break
        try:
            choice = float(choice)
            if choice > 0:
                break
            else:
                print("Invalid input!")
        except:
            print("Invalid input!")

    if choice and choice != '0':
        weight = choice

    while True:
        print("Enter 1 to assign an existing owner, or 0 to add a new owner to the database")
        choice = input("=> ")
        sleep(SHORT_PAWS)
        if choice == '1':
            choice = selectOwnerMenu()

            if choice:
                choice = choice[0]
                break
            else:
                print("Invalid input!")
        
        elif choice == '0':
            choice = addOwnerMenu()
                
            if choice:
                if TESTING_MODE:
                    print(choice)
                else:
                    choice = addOwner(choice)
                break
            else:
                print("Invalid input!")


        else:
            print("Invalid input!")

    if choice and choice != '0':
        owner = choice
        
        
    if TESTING_MODE:
        cur.execute("SELECT cat_id FROM Cats ORDER BY cat_id DESC LIMIT 1;")
        cat_id = cur.fetchone()[0] + 1
    return ((cat_id, name, birthdate, color, breed, weight), owner)

"""
Adds cat to database.
Arguments: Cat and owner
Returns: Cat added.
"""
def addCat(cat, owner_id):
    cur.execute("INSERT INTO Cats (name, birthdate, color, breed, weight) VALUES(?, ?, ?, ?, ?)", cat[1:])
    cur.execute("SELECT cat_id FROM Cats ORDER BY cat_id DESC LIMIT 1;")
    cat_id = cur.fetchone()[0]
    cur.execute("INSERT INTO CatsOwners VALUES(?, ?)", (cat_id, owner_id))
    cur.execute("SELECT * FROM Cats WHERE cat_id = ?", (cat_id,))
    cat = cur.fetchone()
    conn.commit()
    return cat

"""
Menu for updating a cat's info.
Arguments: Cat.
Returns: Cat, field being updated, updated value.
"""
def updateCatMenu(cat):
    print("What would you like to update?")
    print("Enter 1 to update name, 2 to update weight, 3 to add an owner, 4 to remove an owner, or 0 to exit")

    choice = None
    choice2 = None
    while choice not in ('1', '2', '3', '4', '0'):
        choice = input("=> ")
        sleep(SHORT_PAWS)
    if choice == '1':
        choice = 'name'

        while True:
            print("Enter the cat's name")
            choice2 = input("=> ")
            sleep(SHORT_PAWS)
            if choice2.replace("-", "").replace("'", "").replace(" ", "").isalpha() and len(choice) <= 20:
                break
            else:
                print("Invalid input!")
          
    elif choice == '2':
        choice = 'weight'
        choice2 = None

        while True:
            print("Enter the cat's weight, or 0 to leave blank")
            choice2 = input("=> ")
            sleep(SHORT_PAWS)
            if choice2 == '0':
                break

            try:
                choice2 = float(choice2)
                if choice2 > 0:
                    break
                else:
                    print("Invalid input!")
            except:
                print("Invalid input!")
        
        
    elif choice == '3':
        choice = 'ownerAdd'
        owners = cur.execute("SELECT Owners.owner_id, name FROM OWNERS Join CatsOwners on Owners.owner_id = CatsOwners.owner_id WHERE CatsOwners.cat_id = ?", (cat[0],))
        for owner in owners:
            print(f"{owner[1]}, ({owner[0]})")
        choice2 = selectOwnerMenu()

        if choice2:
            cur.execute("SELECT * FROM CatsOwners where cat_id = ? and owner_id = ?", (cat[0], choice2[0]))
            exists = cur.fetchmany()

            if exists:
                print("Owner already added!")
                return

    
    elif choice == '4':
        cur.execute("SELECT Owners.owner_id, name FROM OWNERS Join CatsOwners on Owners.owner_id = CatsOwners.owner_id WHERE CatsOwners.cat_id = ?", (cat[0],))
        owners = cur.fetchall()

        
        if len(owners) > 1:
            for owner in owners:
                print(f"{owner[1]}, ({owner[0]}_")
            choice = 'ownerRemove'
            choice2 = selectOwnerMenu()
        else:
            print("Owner can't be removed, at least 1 owner is required!")
            return
    elif choice == '0':
        return
    else:
        print("Invalid input!")
    
    return(cat, choice, choice2)
    
"""
Updates a cat's info
Arguments: cat, field being updated, value being updated.
"""
def updateCat(cat, field, value):

    if field == 'ownerAdd':
        cur.execute("SELECT * FROM CatsOwners where cat_id = ? and owner_id = ?", (cat[0], value[0]))
        exists = cur.fetchmany()
        if not exists:
            cur.execute("INSERT INTO CatsOwners VALUES(?, ?)", (cat[0], value[0]))
            conn.commit()
        else:
            print("Owner already added!")
    elif field == 'ownerRemove':
        exists = cur.execute("SELECT * FROM CatsOwners where cat_id = ? and owner_id = ?", (cat[0], value[0]))

        if len(exists) > 1:
            cur.execute("DELETE FROM CatsOwners WHERE cat_id = ? AND owner_id = ?)", (cat[0], value[0]))
            conn.commit()
    else:
        cur.execute(f"UPDATE Cats SET {field} = ? WHERE Cats.cat_id = ?;", (value, cat[0]))
        conn.commit()
    cur.execute("SELECT * FROM Cats WHERE cat_id =?", (cat[0],))
    return cur.fetchone()
"""
Menu for deleting a cat.
Arguments: Cat.
Returns: Cat being deleted.
"""
def deleteCatMenu(cat):
    choice = None
    while True:
        print("Enter 1 to confirm or 0 to cancel")
        choice = input("=> ")
        sleep(SHORT_PAWS)
        if choice in ('1', '0'):
            break
        else:
            print("Invalid input!")

    if choice == '1':
        return cat
    else:
        return None

"""
Deletes cat from the database.
Arguments: Cat being deleted.
"""
def deleteCat(cat):
    cur.execute("DELETE FROM CatsFoods WHERE cat_id = ?", (cat[0],))
    cur.execute("DELETE FROM CatsOwners WHERE cat_id = ?", (cat[0],))
    cur.execute("DELETE FROM Cats WHERE cat_id = ?", (cat[0],))
    conn.commit()

"""
Menu which displays a cat's info
"""
def catProfileMenu(cat):
    print(f"- {cat[1]} ({cat[0]}) -")
    print(f"Birthdate: {cat[2]}")
    print(f"Color: {cat[3]}")
    print(f"Breed: {cat[4]}")
    print(f"Weight: {cat[5]}")
    cur.execute("SELECT * FROM Owners JOIN CatsOwners ON Owners.owner_id = CatsOwners.owner_id WHERE CatsOwners.cat_id = ?;", (cat[0],))
    owners = cur.fetchall()
    
    if TESTING_MODE:
        print("Owner's may be missing when TESTING_MODE is enabled.")

    if len(owners) > 1:
        print("Owners:")
        for owner in owners:
            print(f"        {owner[1]} ({owner[0]})")
        
    elif len(owners) == 1:
        print(f"Owner: {owners[0][1]} ({owners[0][0]})")
    else:
        print("Missing Owner!")
    

    cur.execute("SELECT * FROM CatsFoods NATURAL JOIN Foods WHERE cat_id = ?;", (cat[0],))
    meals = cur.fetchall()
    

    if len(meals) == 1:
        print(f"Meal: {meals[0][3]}, {meals[0][4]} ({meals[0][1]}) on {meals[0][2]} ")
    elif len(meals) > 1:
        print("Meals:")

        for meal in meals:
            print(f"       {meal[3]}, {meal[4]} ({meal[1]}) on {meal[2]}")

def catMainMenu():
    choice = None
    cat = None
    while True:
        print("Enter 1 for an existing cat, or 0 to add a new cat to the database")
        choice = input("=> ")
        sleep(SHORT_PAWS)
        if choice in ('1', '0'):
            break
        else:
            print("Invalid Input!")
    
    if choice == '1':
        cat = selectCatMenu()
    elif choice == '0':
            temp = addCatMenu()
        
            if temp:
                if TESTING_MODE:
                    cat = temp[0]
                    print(temp)
                else:
                    cat = addCat(temp[0], temp[1])
    
    if not cat:
        return

    while True:
        print("Enter 1 view profile, 2 to update info, 3 to delete, 4 to feed the cat, or 0 to exit")
        choice = input("=> ")
        sleep(SHORT_PAWS)
        if choice == '1':
            catProfileMenu(cat)

        elif choice == '2':
            temp = updateCatMenu(cat)

            if temp:
                if TESTING_MODE:
                    print(temp)
                else:
                    cat = updateCat(temp[0], temp[1], temp[2])
        elif choice == '3':
            temp = deleteCatMenu(cat)

            if temp:
                if TESTING_MODE:
                    print(temp)
                else:
                    deleteCat(temp)
            break
        elif choice == '4':
            temp = feedCatMenu(cat)

            if temp:
                if TESTING_MODE:
                    print(temp)
                else:
                    feedCat(temp[0], temp[1], temp[2])
        elif choice == '0':
            break
        else:
            print("Invalid input!")
"""
Selects an owner based on owner's name or ID.
Returns: owner.
"""
def selectOwnerMenu():
    onlyID = False
    owner = None
    while not owner:
        if onlyID:
            pass
        else:
            print("Enter the owner's name, ID, or 0 to exit")
        
        choice = input("=> ")
        sleep(SHORT_PAWS)
        if choice == '0':
            break
        try:
            choice = int(choice)
        except:
            cur.execute("SELECT * FROM Owners WHERE Owners.owner_id = ? or Owners.name = ?;", (choice, choice))
            results = cur.fetchall()

            #If there are multiple owner with the same name, the user will need to specify the cat based on the ID.

            if len(results) > 1:
                onlyID = True
                for result in results:
                    print(f"{result[1]}, ({result[0]})")
            elif results:
                onlyID = False
                owner = results[0]
            else:
                onlyID = False
                print("Owner not found!")

        else:
            cur.execute("SELECT * FROM Owners WHERE Owners.owner_id = ? or Owners.name = ?;", (choice, choice))
            onlyID = False
            cur.execute("SELECT * FROM Owners WHERE Owners.owner_id = ?;", (choice,))
            owner = cur.fetchone()

            if not owner:
                print("Owner not found!")

    
    return owner

"""
Menu for adding a new owner.
Returns: Owner.
"""
def addOwnerMenu():
    owner_id = None
    name = None
    phone_number = None
    
    while True:
        print("Enter the owner's first name")
        choice = input("=> ")
        sleep(SHORT_PAWS)
        if choice.replace("-", "").replace("'", "").isalpha() and len(choice) <= 20:
            break
        else:
            print("Invalid input!")

    name = choice

    while True:
        print("Enter the owner's last name")
        choice = input("=> ")
        sleep(SHORT_PAWS)
        if choice.replace("-", "").replace("'", "").isalpha() and len(choice) <= 20:
            break
        else:
            print("Invalid input!")

    name += " " + choice

    while True:
        print("Enter the owner's phone number")
        choice = input("=> ")
        sleep(SHORT_PAWS)
        choice = choice.replace("-", "").replace("'", "").replace("(", "").replace(")","")
        
        if not choice.isnumeric():
            print("Invalid input!")
            continue

        # Allows for a variety of phone number formats.
        if len(choice) == 7:
            choice = "1802" + choice
            break
        elif len(choice) == 10:
            choice = "1" + choice
            break
        elif len(choice) == 11:
            break
        else:
            print("Invalid input!")

    phone_number = choice
    
    if TESTING_MODE:
        cur.execute("SELECT owner_id FROM Owners ORDER BY owner_id DESC LIMIT 1;")
        owner_id = cur.fetchone()[0] + 1
    return (owner_id, name, phone_number)

"""
Adds owner to database.
Arguments: Owner being added
Returns: Owner being added.
"""
def addOwner(owner):
    cur.execute("INSERT INTO Owners(name, phone_number) VALUES(?, ?)", owner[1:])
    conn.commit()
    cur.execute("SELECT owner_id FROM Owners ORDER BY owner_id DESC LIMIT 1;")
    owner_id = cur.fetchone()[0]
    cur.execute("SELECT * FROM Owners WHERE owner_id = ?", (owner_id,))
    owner = cur.fetchone()
    return owner

"""
Updates owner info.
Arguments: Owner being updated.
Returns: Owner being updated, field being updated, value being updated.
"""
def updateOwnerMenu(owner):
    print("What would you like to update?")
    print("Enter 1 to update name, 2 to update phone number, or 0 to exit. Note, Adding or removing cats can be done through the cat's menu")

    choice = None
    choice2 = None
    while choice not in ('1', '2', '0'):
        choice = input("=> ")
        sleep(SHORT_PAWS)
    if choice == '1':
        choice = 'name'

        while True:
            print("Enter the owners's name")
            choice2 = input("=> ")
            sleep(SHORT_PAWS)
            if choice2.replace("-", "").replace("'", "").replace(" ", "").isalpha() and len(choice) <= 20:
                break
            else:
                print("Invalid input!")
    elif choice == '2':
        choice = 'phone_number'
        while True:
            print("Enter the owner's phone number")
            choice2 = input("=> ")
            sleep(SHORT_PAWS)
            choice2 = choice2.replace("-", "").replace("'", "").replace("(", "").replace(")","")
            
            if not choice2.isnumeric():
                print("Invalid input!")
                continue

            # Allows for a variety of phone number formats.
            if len(choice2) == 7:
                choice2 = "1802" + choice2
                break
            elif len(choice2) == 10:
                choice2 = "1" + choice2
                break
            elif len(choice2) == 11:
                break
            else:
                print("Invalid input!")
        
    elif choice == '0':
        return

    return (owner, choice, choice2)
    
          
"""
Updates owner.
Arguments: Owner being updated, value being updated, Field being updated.
"""
def updateOwner(owner, field, value):
    cur.execute(f"UPDATE Owners SET {field} = ? WHERE Owners.owner_id = ?;", (value, owner[0]))
    conn.commit()
    cur.execute("SELECT * FROM Owners WHERE owner_id = ?", (owner[0],))
    return cur.fetchone()

"""
Menu for deleting an owner.
Arguments: Owner being deleted.
Returns: Owner being deleted.
"""
def deleteOwnerMenu(owner):
    choice = None
    while True:
        print("Enter 1 to confirm or 0 to cancel")
        choice = input("=> ")
        sleep(SHORT_PAWS)
        if choice in ('1', '0'):
            break
        else:
            print("Invalid input!")

    if choice == '1':
        cur.execute("SELECT num_owners FROM CatsOwners NATURAL JOIN (SELECT cat_id, COUNT(owner_id) as num_owners FROM CatsOwners GROUP BY cat_id) WHERE owner_id = ? ORDER BY num_owners DESC LIMIT 1", (owner[0],))
        num_owners = cur.fetchone()
        
        if num_owners:
            if num_owners[0] > 1:
                return owner
            else:
                print("This owner selected is the sole owner for at least 1 cat and can't be removed!")
        return None

    else:
        return None
    
"""
Deletes owner from database.
Arguments: Owner being deleted.
"""
def deleteOwner(owner):
    cur.execute("DELETE FROM CatsOwners WHERE owner_id = ?;", (owner[0]))
    cur.execute("DELETE FROM Owners WHERE owner_id = ?;", (owner[0]))
    conn.commit()

"""
Shows owner info
Arguments: Owner.
"""
def ownerProfileMenu(owner):
    print(f"- {owner[1]} {owner[0]} -")
    print(f"Phone number: {owner[2][0]} ({owner[2][1:4]}) {owner[2][4:7]}-{owner[2][7:11]}")
    cur.execute("SELECT * FROM Cats NATURAL JOIN CatsOwners WHERE owner_id = ?;", (owner[0],))
    cats = cur.fetchall()

    if len(cats) == 0:
        print("Cats: None")
    elif len(cats) == 1:
        print(f"Cat: {cats[0][1]} ({cats[0][0]})")
    else:
        print("Cats: ")
        for cat in cats:
            print(f"     {cat[1]} ({cat[0]})")


def ownerMainMenu():
    choice = None
    owner = None
    while True:
        print("Enter 1 for an existing owner, or 0 to add a new owner to the database")
        choice = input("=> ")

        if choice in ('1', '0'):
            break
        else:
            print("Invalid Input!")
    
    if choice == '1':
        owner = selectOwnerMenu()
    elif choice == '0':
            temp = addOwnerMenu()
        
            if temp:
                if TESTING_MODE:
                    owner = temp
                    print(temp)
                else:
                    owner = addOwner(temp)

    if not owner:
        return

    while True:
        print("Enter 1 view profile, 2 to update info, 3 to delete, or 0 to exit")
        choice = input("=> ")
        sleep(SHORT_PAWS)
        if choice == '1':
            ownerProfileMenu(owner)
        elif choice == '2':
            temp = updateOwnerMenu(owner)
            
            if temp:
                if TESTING_MODE:
                    print(temp)
                else:
                    owner = updateOwner(temp[0], temp[1], temp[2])
        elif choice == '3':
            temp = deleteOwnerMenu(owner)
            
            if temp:
                if TESTING_MODE:
                    print(temp)
                else:
                    deleteOwnerMenu(temp)
            
            break
        elif choice == '0':
            break
        else:
            print("Invalid input!")  

"""
Prints the cat food available.
"""
def viewFoodMenu():   
    print("Foods Available:")
    cur.execute("SELECT * FROM Foods;")         
    results = cur.fetchall()

    for result in results:
        print(f"                 {result[1]}, {result[2]} ({result[0]})")

"""
Menu for selecting cat food.
"""
def selectFoodMenu():
    onlyID = False
    
    food = None
    while not food:
        if onlyID:
            print("Enter the food's ID")
        else:
            print("Enter the food's name, ID, or 0 to exit")
        choice = input("=> ")

        if choice == '0':
            return 
        try:
            choice = int(choice)
        except:
            cur.execute("SELECT * FROM Foods WHERE Foods.name = ?", (choice,))
            results = cur.fetchall()

            if len(results) > 1:
                
                #If there are multiple foods with the same name, the user will need to specify the food based on the ID.
                onlyID = True
                for result in results:
                    print(f"{result[1]}, ({result[0]})")
            elif results:
                onlyID = False
                food = results[0]
            else:
                print("Invalid input!")
                onlyID = False
        else:
            onlyID = False
            cur.execute("SELECT * FROM Foods WHERE Foods.food_id = ?;", (choice,))
            food = cur.fetchone()

            if not food:
                print("Invalid input!")

    return food


"""
Menu for feeding a cat.
Input
"""
def feedCatMenu(cat):
    viewFoodMenu()
    food = selectFoodMenu()

    if not food:
        return
    
    while True:
        print("Enter the date of the meal, or 0 to use today's date")
        choice = input("=> ")

        if choice == '0':
            return(cat, food, datetime.today().strftime("%m/%d/%Y"))

        try:
            if datetime.strptime(choice.strip(), "%m/%d/%Y") <= datetime.today():
                return (cat, food, choice)
            else:
                print("Invalid input!")
        except:
            print("Invalid input!")

def feedCat(cat, food, date):
    cur.execute("INSERT INTO CatsFoods VALUES(?, ?, ?);", (cat[0], food[0], date))
    conn.commit()

"""
Shows statistics and graphs based on the weight and diet.
"""
def viewStatsMenu():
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
            cats_data['Weight'].append(result[1] if result[1] else 0)
            cats_data['Number of Meals'].append(result[2] if result[2] else 0)
    graph_height = 5
    for attribute in cats_data:
            graph_height = max(graph_height, max(cats_data[attribute]))

    print(f"The average weight of a cat is {sum(cats_data['Weight']) / len(cats_data['Weight']):.2f} pounds")
    df = pd.DataFrame(cats_data)
    print(f"The average number of meals eaten at the daycare is {sum(cats_data['Number of Meals']) / len(cats_data['Number of Meals']):.2f}.")
    df = pd.DataFrame(cats_data)
    correlation = df['Weight'].corr(df['Number of Meals'])
    
    print(f"The correlation between a cat's weight and the number of meals they've eaten at the daycare is {correlation:.2f}")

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
    plt.xticks(rotation= 360-45)
    ax.legend(loc='upper left', ncols=2)


    ax.set_ylim(0, graph_height * 1.2)

    plt.show()

    # End of bar chart.

if __name__ == "__main__":
    conn = get_db()
    cur = conn.cursor()

    while True:
        print("What would you like to do?")
        print("Enter 1 to open the cat menu, 2 to open the owner menu, 3 to view cat statistics, 4 to view a shopping list, or 0 to close the program")
        choice = input("=> ")

        match choice:
            case "1":
                catMainMenu()
                sleep(SHORT_PAWS)
            case "2":
                ownerMainMenu()
                sleep(SHORT_PAWS)
            case "3":
                viewStatsMenu()
                sleep(SHORT_PAWS)
            case "4":
                getList()
                sleep(SHORT_PAWS)
                print()
            case '0':
                break
            case _:
                print("Invalid input!")
                sleep(SHORT_PAWS)
   