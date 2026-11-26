import json
import LostAndFound_logic as lostandfound

with open("users.json", "r") as file:
    users = json.load(file)


username= input("Enter your username: ")
password = input ("Enter your password: ")

for user in users["users"]:
    if username == user["username"] and password == user["password"]:
        if user["role"] == "admin":
            selected_item = int(input("Please enter the item ID you want to update: "))
            update = lostandfound.Update_Item_Status(selected_item)
            print(update)
            break
        else:
            print("Welcome to Lost and Found\n1.to report a lost item\n2.to exit")
            while user["role"] == "user":
                user_input = int(input("Please enter your choice: "))

                match user_input:
                    case 1:
                        item_name = input("Please enter item name: ")
                        item_description = input("Please enter item description: ")
                        item_location = input("Please enter item location: ")
                        report = lostandfound.Report_Item(
                                                            item_name.lower()
                                                          , item_description.lower()
                                                          , item_location.lower())
                        print(report)

                    case 2:
                        print("Thank you for using this program")
                        break
                    case _:
                        print("invalid input Please enter your choice")
            break

else:
    print("Username or Password is incorrect")