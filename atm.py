#!/usr/bin/python3
import getpass
import os
import time

# ==============================
# ATM Simulation System (400+ lines)
# ==============================

# Predefined users
users = ["vasanth", "praveen", "kumar"]
pins = ["2727", "2222", "3333"]
amounts = [1000, 2000, 3000]

# Maximum login attempts
MAX_ATTEMPTS = 3

# Helper function for printing decorated messages
def print_box(msg):
    print("-" * (len(msg) + 10))
    print("*" * (len(msg) + 10))
    print(msg.center(len(msg) + 10))
    print("*" * (len(msg) + 10))
    print("-" * (len(msg) + 10))

# Clear screen simulation
def clear():
    print("\n" * 3)

# Login function
def login():
    count = 0
    while True:
        username = input("\nENTER USER NAME: ").lower()
        if username in users:
            user_index = users.index(username)
            break
        else:
            print_box("INVALID USERNAME - TRY AGAIN")
    
    while count < MAX_ATTEMPTS:
        pin = getpass.getpass("PLEASE ENTER PIN: ")
        if pin == pins[user_index]:
            print_box("LOGIN SUCCESSFUL")
            return user_index
        else:
            count += 1
            print_box(f"INVALID PIN - {MAX_ATTEMPTS - count} ATTEMPTS LEFT")
    
    print_box("3 UNSUCCESSFUL ATTEMPTS - CARD LOCKED")
    exit()

# Display main menu
def main_menu(user_index):
    while True:
        print("\n==============================")
        print("        ATM MAIN MENU         ")
        print("==============================")
        print("1. View Balance")
        print("2. Withdraw Money")
        print("3. Deposit Money")
        print("4. Change PIN")
        print("5. Transfer Money")
        print("6. Quit")
        print("==============================")
        choice = input("SELECT AN OPTION (1-6): ").strip()

        if choice == "1":
            view_balance(user_index)
        elif choice == "2":
            withdraw(user_index)
        elif choice == "3":
            deposit(user_index)
        elif choice == "4":
            change_pin(user_index)
        elif choice == "5":
            transfer_money(user_index)
        elif choice == "6":
            quit_atm()
        else:
            print_box("INVALID OPTION - PLEASE TRY AGAIN")

# View balance
def view_balance(user_index):
    print_box(f"{users[user_index].capitalize()}, YOUR BALANCE IS: {amounts[user_index]} INR")

# Withdraw money
def withdraw(user_index):
    try:
        cash_out = int(input("ENTER AMOUNT TO WITHDRAW: "))
        if cash_out <= 0:
            print_box("WITHDRAWAL AMOUNT MUST BE POSITIVE")
        elif cash_out % 10 != 0:
            print_box("AMOUNT MUST BE IN MULTIPLES OF 10 EURO")
        elif cash_out > amounts[user_index]:
            print_box("INSUFFICIENT BALANCE")
        else:
            amounts[user_index] -= cash_out
            print_box(f"SUCCESS! NEW BALANCE: {amounts[user_index]} EURO")
    except ValueError:
        print_box("INVALID INPUT - ENTER NUMERIC VALUE")

# Deposit money
def deposit(user_index):
    try:
        cash_in = int(input("ENTER AMOUNT TO DEPOSIT: "))
        if cash_in <= 0:
            print_box("DEPOSIT AMOUNT MUST BE POSITIVE")
        elif cash_in % 10 != 0:
            print_box("AMOUNT MUST BE IN MULTIPLES OF 10 EURO")
        else:
            amounts[user_index] += cash_in
            print_box(f"SUCCESS! NEW BALANCE: {amounts[user_index]} EURO")
    except ValueError:
        print_box("INVALID INPUT - ENTER NUMERIC VALUE")

# Change PIN
def change_pin(user_index):
    old_pin = getpass.getpass("ENTER CURRENT PIN: ")
    if old_pin != pins[user_index]:
        print_box("INCORRECT CURRENT PIN")
        return

    new_pin = getpass.getpass("ENTER NEW PIN (4 digits): ")
    if not new_pin.isdigit() or len(new_pin) != 4:
        print_box("PIN MUST BE 4 DIGITS")
        return
    if new_pin == pins[user_index]:
        print_box("NEW PIN CANNOT BE SAME AS OLD PIN")
        return

    confirm_pin = getpass.getpass("CONFIRM NEW PIN: ")
    if new_pin != confirm_pin:
        print_box("PIN MISMATCH - TRY AGAIN")
    else:
        pins[user_index] = new_pin
        print_box("PIN SUCCESSFULLY CHANGED")

# Transfer money between users
def transfer_money(user_index):
    recipient = input("ENTER RECIPIENT USERNAME: ").lower()
    if recipient not in users:
        print_box("RECIPIENT NOT FOUND")
        return
    recipient_index = users.index(recipient)

    try:
        amount = int(input("ENTER AMOUNT TO TRANSFER: "))
        if amount <= 0:
            print_box("TRANSFER AMOUNT MUST BE POSITIVE")
        elif amount > amounts[user_index]:
            print_box("INSUFFICIENT BALANCE FOR TRANSFER")
        else:
            amounts[user_index] -= amount
            amounts[recipient_index] += amount
            print_box(f"TRANSFER SUCCESSFUL! NEW BALANCE: {amounts[user_index]} EURO")
    except ValueError:
        print_box("INVALID INPUT - ENTER NUMERIC VALUE")

# Quit ATM
def quit_atm():
    print_box("THANK YOU FOR USING OUR ATM. GOODBYE!")
    exit()

# ==============================
# Main Program Execution
# ==============================
if __name__ == "__main__":
    clear()
    print_box("WELCOME TO THE ATM SYSTEM")
    user_index = login()
    main_menu(user_index)
