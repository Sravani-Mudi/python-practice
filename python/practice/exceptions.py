# try:
#     a = int(input())
#     b = int(input())
#     print(a/b)
# except:
#     print("code has zero division error")
# else:
#     print("code doesn't have any error")
# finally:
#     print("code executed")            

#print(10/0)
#raise keyword
# def div(x,y):
#     if y==0:
#         raise ZeroDivisionError()
# try:
#     div(10,0)
# except:
#     print("division with zero")  
    
#     #second type
#     def div(x,y):
#         if y==0:
#             raise ZeroDivisionError()
#         return(x/y)
#     #div(3,0)
#     #exception handling
#     try:
#         div(10,0)#error code
#     except:       
#      print("division with zero")


#custom exception 
#if user want to create an exception ,we can call it as custom eception
# class NegativeBalanceError(Exception):
#     pass
# def withdraw(amount):
#     balance = 10000
#     if amount<0:
#         raise NegativeBalanceError()
#     balance = balance-amount
#     return f'{amount} withdraw,current balance is {balance}'
    #withdraw(-500)
# try:
#     withdraw(-500)
#     print(a)
# except:
#     print("amount is negative")    


#practice:

try:
    password = input("sravani06: ")

    if len(password) < 8:
        raise Exception("Password must contain at least 8 characters")

    print("Password Accepted")

except Exception as e:
    print("Error:", e)

finally:
    print("Password Checking Completed")


    
    