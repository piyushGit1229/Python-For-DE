class InsufficientBalanceError(Exception):
    pass


def withdraw(balance , amount):
    if amount > balance:
        raise InsufficientBalanceError("Insufficient account balance")

    
    return balance - amount

try:
    print(withdraw(100,1000))

except InsufficientBalanceError as e: 
    print("Error" , e)