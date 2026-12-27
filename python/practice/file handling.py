# file = open("students.txt","w")
# file.write("Hi STUDENTS")
# file = open("students.txt","r")
# data=file.read()
# print(data)

#again we are writing the data which means, previous data will be override/erase an  
# file = open("students.txt","w")
# file_data = '''hello students
#                      how are you?'''
# file.write(file_data)

#to prevent data loss , we need to open the file in append mode - 'a'
# file = open("students.txt","a")
# new_data = ("welcome to python programming")
#file.write(new_data)
# #reading the data from the file
#file = open("students")f
#print(file.read())
#file.close()

# file = open("students.txt","a")
# new_data = '''\ni can do
# i will definetely achieve this
# iam the best'''
# file.write(new_data)
# file = open("students ,txt","r")
# data = file.read()
# print(data)
# file.close()

#
file = open("students.txt","r")
#readline()will read each and every line one by one 
#print(file.readline())
#print(file.readline())
#for line in file:
#print(line)
print(file.readlines())

# with open("students.txt","r")as file:
#     for line in file:
#         print(line)

# with open("sample.csv","w") as f1:
#     f1.write("name,id,marks")
#     with open("sample.csv","a") as f1:
#         f1.write( )
    
    
    
# def generator(x):
#     yield x
#     yield x+1
#     yield x+2
#     result = genertor(10)
#     print(result)
#     for i in result:
#         print(i) 
#         #print(next(result))
#         #print(next(result))
#         #print(next(result))
#         #print(next(result))

