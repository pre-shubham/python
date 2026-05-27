def add_vat(price, vat_rate):
    return price + (price * vat_rate)/100

order = [100, 150, 200]

for price in order:
    final_price = add_vat(price, 10)
    print(f"orignal: {price}, Final with vat: {final_price}")