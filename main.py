from coffee_maker import CoffeeMaker
from menu import Menu,MenuItem
from money_machine import MoneyMachine
money=MoneyMachine()
money.report()
coffee=CoffeeMaker()
coffee.report()
is_on=True
menu=Menu()
while is_on:
    option=menu.get_items()
    choice=input(f"Hello! What would u like to have? {option}: ")
    if choice=='off':
        is_on=False
    elif choice=='report':
        coffee.report()
        money.report()
    else:
        drink=menu.find_drink(choice)
        if coffee.is_resource_sufficient(drink) and money.make_payment(drink.cost):
                 coffee.make_coffee(drink)



