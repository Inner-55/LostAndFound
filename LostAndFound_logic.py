import datetime as dt
import json
import os

if os.path.exists("Items.json"):
    with open("Items.json", "r") as file:
        items = json.load(file)
else:
    items = []

i = max([item["id"] for item in items], default=0)

def Report_Item (name,description,location):
    global i
    report_date = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if name == "" or description == "" or location == "":
        return "Please enter all the required information (Item name,description,location)"
    else:
        i += 1
        lost_item = {'id':i,'name':name,'description':description,'location':location,'time': report_date,"found":False}
        items.append(lost_item)
        with open("Items.json", "w") as file:
            json.dump(items, file, indent=4)
        return "Item Reported Successfully Thank You <3"

def Update_Item_Status ():
    with open("Items.json", "r") as file:
        json_data = json.load(file)

    for item in json_data:
        print(f'{item["id"]} : {item["name"]}')

    selected_item = int(input("Please enter the item ID you want to update: "))

    for item in json_data:
        if selected_item == item["id"]:
            item["found"] = True

            with open("Items.json", "w") as file:
                json.dump(json_data, file, indent=4)

            return "Item status updated successfully!"

    return "Item ID not found."