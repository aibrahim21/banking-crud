from datetime import datetime
import random
import string
from unittest import case

accounts = {}
#create cx id using random
def generate_cx_id():
    while True:
        new_id= ""
        for i in range(6):
            new_id+=random.choice(string.digits)
        if new_id not in accounts:
            return new_id

#create_account function
def create_account():
    #cx_info
    new_cx = generate_cx_id()
    name =input("Enter your name: ")
    dof = input("Enter your DOB (YYYY-MM-DD): ")
    gender = input("Enter your gender: ")
    phone_number = input("Enter your phone number: ")
    card_number = input("Enter your Card Number: ")

    #account_info
    accounts[new_cx] ={
        "name":name,
        "dof":dof,
        "gender":gender,
        "phone_number":phone_number,
        "card_number":card_number,
        "cx_since":datetime.now(),
        "balance":0,
        "acc_status":"Active",
        "history":[],

    }
    print(f"Account created! Your customer ID is {new_cx}")

#reading cx data
def read_accounts(cx_id):
    try:
        acc = accounts[cx_id]
        print(f"Account {cx_id} is {acc['acc_status']}")
        print(f"account holder's name is {acc['name']} and dof is {acc['dof']}")
        print(f"current balance is {acc['balance']}")
        print(f" account status is {acc['acc_status']}")
        print(f" phone number is {acc['phone_number']}")
        print(f" Card number is {acc['card_number']}")
        print(f"history is {acc['history']}")
    except KeyError:
        print(f"Account {cx_id} does not exist")

def update_account(cx_id):
    try:
        acc = accounts[cx_id]
    except KeyError:
        print(f"Account {cx_id} does not exist")
        return

    try:
        choice = int(input("Enter your choice to update: 1) Account's holder name  2) Date Of Birth  3) phone number  4) gender: "))
    except ValueError:
        print("You entered an invalid choice")
        return

    detail = ""
    match choice:
        case 1:
            acc['name'] = input("Enter name: ")
            detail = f"changed account's name to {acc['name']}"
        case 2:
            acc['dof'] = input("Enter DOF: ")
            detail = f"changed DOF to {acc['dof']}"
        case 3:
            acc['phone_number'] = input("Enter phone number: ")
            detail = f"changed phone number to {acc['phone_number']}"
        case 4:
            acc['gender'] = input("Enter gender: ")
            detail = f"changed gender to {acc['gender']}"
        case _:
            print("Invalid choice")
            return

    print(f"Account {cx_id} is {acc['acc_status']} has been updated successfully")

    acc['history'].append({
        "datetime": datetime.now(),
        "type": "Update",
        "detail": detail,
        "balance_after": None,
    })

def deposit(cx_id):
    try:
        acc = accounts[cx_id]
        print(f"Account {cx_id} has a Balance of {acc['balance']}")
    except KeyError:
        print(f"Account {cx_id} does not exist")
        return

    try:
        amount = int(input("Enter amount to deposit: "))
        if amount > 0:
            acc['balance'] += amount
            acc['history'].append({
                "datetime": datetime.now(),
                "type": "Deposit",
                "detail": amount,
                "balance_after": acc['balance'],
            })
            print(f"Account {cx_id} entered: {amount} to the account, the new balance now is: {acc['balance']}")
        else:
            print(f"you entered {amount} which is less than or equal to zero")
    except ValueError:
        print("You entered an invalid amount")
        return

def withdraw(cx_id):
    try:
        acc = accounts[cx_id]
        print(f"Account {cx_id} has a Balance of {acc['balance']}")
    except KeyError:
        print(f"Account {cx_id} does not exist")
        return
    try:
        amount = int(input("Enter amount to withdraw: "))
        if amount > 0:
            if acc['balance'] >= amount:
                acc['balance'] -= amount
                acc['history'].append({
                    "datetime": datetime.now(),
                    "type": "Withdraw",
                    "detail": amount,
                    "balance_after": acc['balance'],

                })
                print(f"You have successfully withdraw {amount} from the account, the new balance now is: {acc['balance']}")
            else:
                print(f"you entered {amount} which is Larger than your balance which is {acc['balance']}")
        else:
            print(f"you entered {amount} which is less than or equal to zero")
    except ValueError:
        print("You entered an invalid amount")
        return

def close_account(cx_id):
    try:
        acc = accounts[cx_id]
        print(f"Account {cx_id} has a Balance of {acc['balance']} Processing process of closing the account")
        acc['acc_status'] = "Closed"
        acc['history'].append({
            "datetime": datetime.now(),
            "type": "Close",
            "detail": acc['acc_status'],
            "balance_after": acc['balance'],

        })
        print(f"Account {cx_id} has been closed successfully")
    except KeyError:
        print(f"Account {cx_id} does not exist")
        return

def main_menu():
    while True:
        print("\n--- Banking System Menu ---")
        print("1) Create Account")
        print("2) Read Account")
        print("3) Update Account")
        print("4) Deposit")
        print("5) Withdraw")
        print("6) Close Account")
        print("7) Exit")

        choice = input("Enter your choice: ")

        match choice:
            case "1":
                create_account()

            case "2":
                read_accounts(input("Enter your customer ID: "))

            case "3":
                update_account(input("Enter your customer ID: "))
            case "4":
                deposit(input("Enter your customer ID: "))
            case "5":
                withdraw(input("Enter your customer ID: "))
            case "6":
                close_account(input("Enter your customer ID: "))
            case "7":
                print("Goodbye!")
                break
            case _:
                print("Invalid choice, please try again")

if __name__ == '__main__':
    # manually inject a test account so we don't have to re-enter data every run
    main_menu()
