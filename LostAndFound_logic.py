import datetime as dt
items = []

def Report_Item (name,description,location):
    i = 0
    report_date = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lost_item = {'id':i+1,'name':name,'description':description,'location':location,'time': report_date,"found":False}
    items.append(lost_item)
    return "Item Reported Successfully Thank You <3"