import smtplib
sender_mail = "mudisravani51@gmail.com"
receiver_mail = "mudisravani51@gmail.com"
password = "sravani8590"
msg ="""Hi dear,
Hope you are doing well.I am very excited to share this news with you.
I have just learnt to how to send Email using python built-in modules 
and i am very interested to learn new things ahead.

Thanks & Regard,
sravanimudi"""
server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()
server.login(sender_mail,password)
server.sendmail(sender_mail,receiver_mail,msg)
server.quit()
print("Mail Sent Succesfully!")
