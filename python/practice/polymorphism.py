class google:
    def employee1(self):
        print("google employee1")
class accenture:
    def employee1(self):
        print("accenture employee1")
e1 = google()
E1 = accenture()
e1.employee1()
E1.employee1()


#method overriding
class google:
    def employee1():
        print("google employee1")
class accenture(google):