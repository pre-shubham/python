branch_a_products = {"bread","milk","butter","jam"}
branch_b_products = {"bread","cheese","butter","ketchup"}
print(f"branch_a_products: {branch_a_products}")
print(f"branch_b_products: {branch_b_products}")

union_product = branch_a_products | branch_b_products
print(f"union product: {union_product}")

union_product = branch_a_products & branch_b_products
print(f"unique product: {union_product}")

branch_a_products = branch_a_products - branch_b_products
print(f"branch a products but not in b: {branch_a_products}")

print(f"Is 'ketchup'is available? {"ketchup" in branch_a_products }")