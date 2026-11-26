import LostAndFound_logic as lostandfound

print("Welcome to Lost and Found\n1.to report a lost item\n2.to exit")

while True:
    user_input = int(input("Please enter your choice: "))

    match user_input:
        case 1:
            item_name = input("Please enter item name: ")
            item_description = input("Please enter item description: ")
            item_location = input("Please enter item location: ")
            report =lostandfound.Report_Item(item_name,item_description,item_location)
            print(report)
        case 2:
            ...
        case _:
            print("invalid input Please enter your choice")