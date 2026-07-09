class marks:
    def __init__(self,marks):
        self.marks=marks
    def __add__(self, other):
        return self.marks * other.marks

s1=marks(78)
s2=marks(88)
print(s1+s2)