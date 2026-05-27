                     #set

essential_spices = {"cardamom", "ginger","cinnamon"}   # this is way write set
optional_spices = {"cloves","ginger","black pepper"}

             # union

all_spices = optional_spices | essential_spices
print(f"all_spices: {all_spices}")

             #intersection 

common_spices = essential_spices & optional_spices
print(f"common_spices: {common_spices}")

      # common subtract from a

only_in_essential = essential_spices - common_spices
print(f"only_in_essential: {only_in_essential}")

        # is present 

print(f"Is 'cloves' in optional spices?: {'cloves'in optional_spices}")
print(f"Is 'cloves' in essential spices?: {'cloves'in essential_spices}")