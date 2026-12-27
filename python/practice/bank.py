balance = 10000
def withdraw(amount):
    global balance
    if amount<balance:
        balance = balance-amount
        return f"{amount}withdrawn,balance in your account is {balance}"
def deposit(amount):
    if amount<0:
        global balance
        if amount<0:
         return"deposit cant be positive using negative value"
    balance = balance+amount
    return f"{amount} deposited,balance in your account is {balance}"
def check_balance():
    return balance
    def check_balance():
            return balance
    def change_pin(card_no,pin):
            if card_no==1234 and pin==1234:
                pin = int(input())