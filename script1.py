# define the menu of cafe
menu = {
    'PIZZA':80,
    'PASTA':50,
    'COFFEE':40,
    'OREO SAHKE':60,
    'SMOOTHIES':70,
    'BURGER':50,
}

#GREETINGS
print("WELCOME TO THE CAFE")
print("PIZZA: RS 80\nPASTA: RS 50\nCOFFEE: RS 40\nOREO SHAKE; RS 60\nSMOOTHIES: RS 70\nBURGER: RS 50\n")

ORDER_TOTAL= 0
# 80+70 = 150

item_1 = input("enter the name of the what you want to order = ")
if item_1 in menu:
    ORDER_TOTAL += menu [ item_1]
    print(f"your item {item_1}has been added to your order")

else:
    print(f"order item_1 is not available yet!")


another_order = input (" Do you want to add another item?(Yes or No)")
if another_order == "yes":
    item_2 = input("enter the name of second item = ")
    if item_2 in menu:
        ORDER_TOTAL+= menu[ item_2]
        print (" item(item_2)has been added to your order")
    else:
        print(f"order item (item_2) is not available")

print(f"The total amount of items  to pay is {ORDER_TOTAL}")

