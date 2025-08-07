class student:
    def __init__(self,age):
        self.age = age 
    def __lt__(self,other):
        if self.age < other.age:
            return "the first student is younger than the second one"
        else:
            return "the second student is younger than the first one"

s1 = student(16)
s2 = student(15)
print(s1 < s2)