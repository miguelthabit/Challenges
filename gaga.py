print("#######*******")
class Number:
    def  __init__(self,value):
        self.value =value

    def __add__(self,other) :
        return Number(self.value + other.value)
    

Num1 = Number(1234567890)
Num2 = Number(1234567980)
results = Num1 + Num2
print(results.value)