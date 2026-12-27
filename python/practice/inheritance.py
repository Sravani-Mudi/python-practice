#single inheritance
# class company:
# #     comapany_name ="codegnan"
# #     def rules(self):
# #         print("work under the comapany")
# # class employee(company):
# #     def work(self):
# #         print("employee work")
# # employee1 = employee()
# # employee1.work()
# # employee1.rules()


# #multiple inheritance
# class employee1:
# #     def fronted(self):
# #         print("employee1 is working on HTML project")
# # class employee2:
# #     def backend(self):
# #         print("employee2 is working on python project")
# # class finalproject(employee1,employee2):
# #     def production(self):
# #         print(" production successfully done")
# # p = finalproject()
# # p.fronted()
# # p.backend()
# # p.production()

#multilevel
# class CEO:
#     def idea(self):
#         print("idea for work")
# class manager(CEO):
#     def assigning_task(self):
#         print("work implementation")
# class employee(manager):
#     def work(self):
#       print("doing the task")
# e1 = employee()
# e1.idea()
# e1.assigning_task()
# e1.work()


#heirarchical inheriatance
# class company:# single parent class
#     def Rules(self):
#         print("follow the company Rules")
# class HR(company):#child1
#     def Hiring(self):
#         print("Hiring the employees")
# class development(company):#child2
#     def building_websites(self):
#         print("developing the websites")
# class sales(company):#child3
#     def sales(self):
#         print("doing sales for the company")
# hr =HR()
# dev = development()
# sale = sales()


# hr.Rules()
# hr.Hiring()
# print()


# dev.building_websites()
# dev.Rules()
# print()   


#hybrid inheritance
class student:
    def reading(self):
        print("reading")
class workingprofessional:
    def work(self):
        print("work")
class workingstudent(student,workingprofessional):#multiple inheriatance
    def  exams(self):
        print("exams")
class internship(workingstudent):#single inheritance
    def intern(self):
        print("intern")
internship_student = internship()
internship_student.reading()
internship_student.work()
internship_student.exams()
internship_student.intern()
           