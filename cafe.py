menu={
    "pizza":40,
    "pasta":50,
    "berger":50,
    "salad":70,
    "cpffee":80,
    }
print("welcome to python restaurant")
print("pizza:Rs40\n pasta:Rs50\n Burger: Rs60\n salad:Rs70\n coffee:Rs80")

order_total=0
item_1=input("enter the name of item you want to order=")
if item_1 in menu:
    order_total+=menu[item_1]
    print(f"your item {item_1} has been added to your order")
else:
    print(f"ordered item {item_1} is not available yet!")
another_order=input("Do you want to add another item? (yes/no)")
if another_order=="yes":
    item_2=input("enter the name of second item=")
    if item_2 in menu:
        order_total+=menu[item_2]
        print("item {item_2} has been added to order")
    else:
        print(f"orderd item {item_2} is not avialable!")

print(f"the total amount of item to pay is {order_total}")        
        
    
      
