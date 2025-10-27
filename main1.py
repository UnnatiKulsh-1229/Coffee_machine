MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 150,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 250,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 300,
    }
}
money=0
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}
profit=0
def resource_avl(o_ingredients):
    for item in o_ingredients:
        if o_ingredients[item] >= resources[item]:
            print(f"Sorry, not enough {item} \n")
            return False
        return True

#Func to find total worth of money inserted
def cnt_coins():
    print("Insert money pls")
    total=int(input("How many 50Rs note: "))*50
    total+=int(input("How many 100Rs note: "))*100
    total+=int(input("How many 200Rs note: "))*200
    total+=int(input("How many 500Rs note: "))*500
    return total

#func to check if given money is sufficient i.e. transaction successful
def check_money(money_recd,drink_cost):
    if(money_recd>=drink_cost):
        global profit
        profit+=drink_cost
        change=round(money_recd-drink_cost,2)
        print(f"Here's the change {change}Rs.\n")
        return True
    else:
        print("Sorry,Insufficient money. Amount has been refunded,Pls collect \n")
        return False

def make_coffee(drink,order_ingre):
    for item in order_ingre:
        resources[item]-=order_ingre[item]
    print(f"Here's your order😁")

#TODO. Welcome and take order
print("Greetings of the day!!")
keep_ordering=True
while keep_ordering:
    choice=input("What would you like to have?\n1.Espresso \n2.Cappuccino \n3.Latte\n")
    if choice=="off":
        keep_ordering=False
    elif choice=='report':
        print(f"water: {resources["water"]}ml \nmilk:{resources["milk"]}ml \ncoffee: {resources["coffee"]}ml \nmoney:{money}")
    else:
        drink=MENU[choice]
        print(drink)
        if resource_avl(drink["ingredients"]):
            payment=cnt_coins()
            if(check_money(payment,drink["cost"])):
                make_coffee(drink,drink["ingredients"])
