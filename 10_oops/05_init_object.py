class chai:
    def __init__(self, chaiName, sugare):
        self.chai = chaiName
        self.sweet = sugare

    def summary(self):
        return f"your {self.chai} chai has sugare {self.sweet}g"


massal = chai('ginger', 120)

print(massal.summary())