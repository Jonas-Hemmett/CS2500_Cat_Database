import csv


def getList():
    foods = {}
    with open("Foods.csv", mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            food_id = row["food_id"]
            food_name = row["name"]

            foods[food_id] = {"name": food_name, "quantity": 0}

    with open("CatsFoods.csv", mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            food_id = row["food_id"]

            foods[food_id]["quantity"] += 1

    print("-- Shopping List --")
    if not foods:
        print("Your shopping list is empty!")
    for f in foods:
        print(f"{foods[f]["name"]} ({f}) - {foods[f]["quantity"]}")

if __name__ == "__main__":
    getList()
