# class PFS71:

#     python_trainer = "nandini"  # class attribute

#     def __init__(self, name, roll_no, marks):
#         self.name = name
#         self.roll_no = roll_no
#         self.marks = marks

#     def attend_class(self):
#         print("attend the class")

#     def exam(self):
#         print("writing the exam")

#     def mock_interviews(self):
#         print("attending mock interviews")

#     def student_details(self):
#         print(self.name)
#         print(self.roll_no)
#         print(self.marks)


# student1 = PFS71("sravani", 101, 90)
# student2 = PFS71("sowmya", 102, 80)

# print(student1.python_trainer)

# # student1.mock_interviews()
# # student1.student_details()
# # student2.student_details()


                    
# class Pfs71:

#     python_trainer = "nandini"

#     # constructor
#     def __init__(self, std_name, std_id, std_marks):
#         self.student_name = std_name
#         self.s_id = std_id
#         self.s_marks = std_marks

#     def student_details(self):
#         print(f"Student Name: {self.student_name}, id is {self.s_id} and marks are {self.s_marks}")

# #     def attend_class(self):
# #         print("attend the class")

# #     def exam(self):
# #         print("writing the exam")

# #     def mock_interviews(self):
# #         print("attending mock interviews")


# # student1 = Pfs71("sravani", 101, 90)
# # student2 = Pfs71("sowmya", 102, 80)

# # print(student1.python_trainer)

# # student1.mock_interviews()
# # student1.student_details()
# # student2.student_details()      

# #atm create using attributes
# balance = 50000
# def__int__(self,card_no,pin):
#     self.card_no = card_noself.pin = pin
# def withdraw(self,amount):
#             global balance
#             self.amount = amount
#             if self.amount <balance:
#                 balance = balance -= self.amount
#             else:
# #                 print("insufficient funds")
# #                 def deposit(self,amount):
# #                     self.amount = amount
# #                     if self.amount<0:
# #                         print("amount cant be negativ")
# #                     _else:
# #                     balance+=self.amount
# #                     def balance_check(self):
# #                         print(f"your balance is {balance}")
                        
# class atm:
#     balance = 50000 #class attribute
#     def __init__(self,card_no,pin):
#      self.card_no =card_no
#     self.pin = pin
#         #self .balance = 1000000 # class attribute
#     def withdraw(self,amount):
#             self.amount = amount
#             #global balance
#             if self.amount<atm.balance:
#                 atm.balance-=self.amount
#                 #balance -=self.amount
#                 print(f"{self.amount}withdrawn ,current balance is {atm.balance}")
#             else:
#                 print("insufficient funds")
#                 def deposit(self,amount):
#                     self.amount = amount
#                     if self.amount<0:
#                         print("amount cant be negativ")
#                     else:
#                      balance+=self.amount
#                     def balance_check(self):
#                        print(f"your balance is {balance}")   
                        
                        
# #instance attributes
# class calculator:
#  def __init__(self,x,y):
#    self.x = x
#    self.y = y
#  def addition(self):
#             return self.x + self.y
#  def subtraction(self):
#             return abs(self.x-self.y)
#  def multiplication(self):
#             return self.x*self.y
#  def division(self):
#         if self.y==0:
#                 print("division with zero can't be possible")
#         else:
#                 return self.x/self.y
# c = calculator(10,20)
# a = c.addition()
# print("addition value is ",a)
# s = c.subtraction()
# print("subtraction value is ",s)
# m = c.multiplication()
# print("multiplication value is ",m)
# d = c.division()
# print("division value is ",d)


# class Employee:
#     def __init__(self,name,ID,salary,project):
#         self.name = name
#         self.ID = ID
#         self._project = project
#         self.__salary = salary 
#     def emp_details(self):
#         print(f"employee name is{self.name},id is {self.ID},and working on{self._project}")
#     def emp_salary(self):
#             return self.__salary
# employee1 = Employee("sravani",101,10000,"visualDSA")
# print(employee1.name)
# print(employee1.ID)
# print(employee1._project)
# # print(employee1._salary)
# print(employee1.emp_salary())



class Employee:
    def __init__(self,name,ID,salary,project):
        self.name = name
        self.ID = ID
        self._project = project
        self.__salary = salary 
    def emp_details(self):
        print(f"employee name is{self.name},id is {self.ID},and working on{self._project}")
    def emp_salary(self):
            return self.__salary
employee1 = Employee("sravani",101,10000,"visualDSA")
#we can access and modify - public and private
print(employee1.name)
employee1.name ="sravani"
print(employee1.ID)
print(employee1._project)
# print(employee1._salary)
print(employee1.emp_salary())


