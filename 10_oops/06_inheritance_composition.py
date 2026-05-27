class BaseChai:
    def __init__(self, type_):
        self.type = type_
    
    def prepare(self):
        print(f"prepare {self.type} chai....")


class massalChai(BaseChai):     # inheritance
    def add_species(self):
        print("clove, sugar, milk")


class chaiBase:     # composition
    chai_cls = BaseChai

    def __init__(self):
        self.chai = self.chai_cls('regular')
    
    def serve(self):
        print(f"serving {self.chai.type} chai in the shop")
        self.chai.prepare()   # FIXED


class fancyChaiShope(chaiBase):   # inheritance and composition
    chai_cls = massalChai     # composition


# Testing
shop = chaiBase()
shop.serve()   # ✅ calls serve properly

fancy = fancyChaiShope()
fancy.serve()   # ✅ calls serve properly
fancy.chai.add_species()    # ✅ works, since chai is massalChai


# fancy.chai_cls.add_species() # gives error


# fancyChaiShope (inherits chaiBase)
#         |
#         v
#    chaiBase.__init__ → self.chai = massalChai("regular")
#         |
#         v
#    fancy.chai  --->  massalChai instance
#                         |
#                         ├── prepare()   (from BaseChai)
#                         └── add_species() (from massalChai)
