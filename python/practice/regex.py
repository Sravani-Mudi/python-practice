# import re
# text = "python programming conducting in room no 1 "
# print(re.match("python",text))
# print(re.search("python",text))
# print(re.findall("python",text))
# text1 = "student"
# print(re.fullmatch("student",text1))
# text2 = re.sub("python","java",text)
# print(text2)


#validate mobile number
# import re
# mobile  ='7125698090'
# pattern = r'\d{10}'
# if re.fullmatch(pattern,mobile):
#     print("valid mobile number")
# else:
#     print("invalid mobile number")
    
# import re
# mobile  ='1125698090'
# pattern = r'[6-9]\d{9}'
# if re.fullmatch(pattern,mobile):
#     print("valid mobile number")
# else:
#     print("invalid mobile number")
    
    # import re
    # mobile  ="+919063658590"
    # pattern = r'\+91[6-9]\d{9}'
    # if re.fullmatch(pattern,mobile):
    #     print("valid mobile number")
    # else:
    #     print("invalid mobile number")
        
# import re
# #remove extra spaces
# sentence = "python       is    in    room  number    2"
# #modified_sentence = "python is in room number 1"
# m = re.sub(r"\s+"," ",sentence)
# print(m)
import re
#valid email 
#s sample_mail = "abc.efg@gmail.com" - r"\w+\.?\w+@\w+\.\w+"
email = "gfqegrh234@gmail.com"
pattern = r"\w+@\w+\.\w+"
if re.fullmatch(pattern,email):
    print("valid email")
else:
     print("invalid email")
     
     