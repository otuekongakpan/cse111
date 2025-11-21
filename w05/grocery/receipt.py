#Reminder of how many days until the New Years Sale begins
import datetime 

now = datetime.date.today()
new_year = datetime.date(now.year + 1, 1, 1)
days_until_sale = (new_year - now).days
formatted_date = datetime.datetime.now().strftime("%a %b %d %H:%M:%S %Y")

PRODUCT_INDEX = 0
NAME_INDEX = 1
PRICE_INDEX = 2
def read_dictionary(filename, key_column_index):
    grocery_dict = {}
    try:
        with open(filename, "rt") as text_file:
            next(text_file)

            for item in text_file:
                n_item = item.strip().split(",")
                key= n_item[key_column_index].strip()
                value = n_item

                name = value[NAME_INDEX]
                price = float(value[PRICE_INDEX])
                grocery_dict[key] = [name, price]
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

    return grocery_dict

def main():
    products_dict = read_dictionary("products.csv", PRODUCT_INDEX)
    print("Bob's Store")

    with open("request.csv", "rt") as text_file:
        requests = []

        next(text_file)

        for file in text_file:
            new_file = file.strip().split(",")
            if len(new_file) < 2:
                continue
            product_id = new_file[0].strip()
            quantity = int(new_file[1].strip())
            requests.append((product_id, quantity))

    subtotal = 0
    no_of_items = 0
    for product_id, quantity in requests:
        try: 
            name, price = products_dict[product_id]  

            subtotal += price
            no_of_items += quantity
            print(f"{name}: {quantity} @ {price}")

        except KeyError:
            print(f"unknown product ID in the request.csv file '{product_id}'")

    if subtotal > 0:
        sales_tax = subtotal * 6 / 100
        total = subtotal + sales_tax
    else:
        sales_tax = 0
        total = 0

        print(f"Number of items: {no_of_items}")
    print(f"Subtotal: {subtotal:.2f}")
    print(f"Sales Tax: {sales_tax:.2f}")
    print(f"Total: {total:.2f}")
    print("Thank you for shopping at Bob's Store")
    print(formatted_date)

    print(f"The New Year's Sale begins in {days_until_sale} days!")
if __name__ == "__main__":
    main()
