import sys                        # code import from python
from fractions import Fraction
from decimal import Decimal

ideal_temp = 95.5
current_temp = 95.499999999999

print(f"Ideal_temp {ideal_temp}")
print(f"current_temp {current_temp}")
print(f"Difference temp {ideal_temp - current_temp}")



ideal_temp = 95.5
current_temp = 95.45

print(f"Ideal_temp {ideal_temp}")
print(f"current_temp {current_temp}")
print(f"Difference temp {ideal_temp - current_temp}")

print(sys.float_info)