LIST_PURCHASES = ["1x Coffe - $3.50", "2x Bread - $2.00", "1x Juice - $1.50"]

def generate_receipt(purchases):
    with open("receipt.txt", "w") as receipt:
        for purchase in purchases:
            receipt.write(purchase + "\n   ")

generate_receipt(LIST_PURCHASES)
