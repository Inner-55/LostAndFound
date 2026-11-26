import datetime as dt
import json
import os

items = []
i = 0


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
    ...