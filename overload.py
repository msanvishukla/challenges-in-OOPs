class a:
    def __init__(self,x):
        self.x = x
    def __lt__(self,other):
        if self.x < other.x:
            return "ob1 is less than ob2"
        else:
            return "ob2 is less than ob1"
    def __eq__(self,other):
        if self.x == other.x:
            return "Both are equal"
        else:
            return "Not equal"
ob1 = a(86)
ob2 = a(81)
print("Passed values: ",ob1.x,ob2.x)
print(ob1 < ob2)
ob3 = a(81)
ob4 = a(81)
print("Passed values: ",ob3.x,ob4.x)
print(ob3 == ob4)