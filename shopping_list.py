import csv


def get_list():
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

    print(foods)


