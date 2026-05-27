class utilies:
    @staticmethod
    def clearStrip(text):
        return [item.strip() for item in text.split(",")]
    
raw = "mango, hdbchjbdc     , hbehbhjdbc     , vsghdvhgd   "
cleaned = utilies.clearStrip(raw)
print(cleaned)


# ➡ clearStrip() is a static method: it doesn’t need self or cls, just performs a utility calculation.
# Exactly! You’ve got it — static methods in Python don’t require you to create an object (instance) of the class.