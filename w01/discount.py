from datetime import datetime 
discount_rate = 0.10
tax_rate = 0.06
today = datetime.now()
dow = today.weekday()
subtotal = float(input("Enter the subtotal: "))
total_order =(f"Total order {subtotal}")
discount = 0
if dow ==2 or dow ==3 or dow ==4:
    if subtotal > 50:
        discount = subtotal * discount_rate
        print(f"Discount {discount}")
    else:
        short = 50 - subtotal
        print(f"You can get a discount by ordering {short} more")


subtotal -= discount
tax = subtotal * tax_rate
total = subtotal + tax  
print(f"Tax: {tax:.2f} ")
print(f"Total Due: {total:.2f} ")

