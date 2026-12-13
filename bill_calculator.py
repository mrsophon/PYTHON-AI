product_name = input("Product_name : ")
product_price = float(input("Price : "))
product_quantity = int(input("Quantity : "))

total = product_price * product_quantity

print("========== RECEIPT ========")
print(f"Product Name : {product_name}")
print(f"Total : {total:.2f} THB.-")