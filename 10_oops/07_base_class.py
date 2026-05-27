class person:
    def __init__(self, fname, lsname):
        self.fname = fname
        self.lsname = lsname

class student(person):
    def __init__(self, fname, lsname, year):
        super().__init__( fname, lsname)
        self.yearOfGradution = year

    def details(self):
        return f"{self.fname} {self.lsname} is passing on year {self.yearOfGradution}"

x = student("shubham", "kumar", 2027)
print(x.details())


