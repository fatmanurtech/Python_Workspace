# Exercise 3 

cart = {
    "customer": {
        "first_name": "FATMANUR",
        "last_name": "CETIN",
        "wallet": 1500
    },
    "products": {
        "notebook": {
            "price": 80,
            "quantity": 3,
            "tags": ["stationery", "paper", "school"]
        },
        "pen": {
            "price": 25,
            "quantity": 4,
            "tags": ["stationery", "school", "writing"]
        },
        "book": {
            "price": 250,
            "quantity": 2,
            "tags": ["paper", "reading", "school"]
        }
    },
    "discount_rate": 0.10,
    "shipping_fee": 45,
    "paid": False
}
# haven't learned capitalize() yet.
full_name = '{} {}'.format(cart["customer"]["first_name"][0] + cart["customer"]["first_name"][1:].lower(),
                                       cart["customer"]["last_name"][0] + cart["customer"]["last_name"][1:].lower())

cart["products"]["pen"]["price"] = 30
notebook_price = (cart["products"]["notebook"]["price"]*cart["products"]["notebook"]["quantity"])
pen_price = (cart["products"]["pen"]["price"]*cart["products"]["pen"]["quantity"])
book_price = (cart["products"]["book"]["price"]*cart["products"]["book"]["quantity"])
price_list = [notebook_price,pen_price,book_price]
total_product = cart["products"]["notebook"]["quantity"] + cart["products"]["pen"]["quantity"] + cart["products"]["book"]["quantity"]
print(total_product)
sub_total = sum(price_list)
discount_amount = (cart["discount_rate"]) * sub_total
final_total = sub_total - discount_amount + cart["shipping_fee"]
change = cart["customer"]["wallet"] - final_total
tags = cart["products"]["notebook"]["tags"] + cart["products"]["pen"]["tags"] + cart["products"]["book"]["tags"]
print(set(tags))
cart["summary"] = {'full_name':full_name,'total_product':total_product,'sub_total':sub_total,'discount_amount':discount_amount,'final_total':final_total,'change':change}
print(cart)
cart["paid"] = True
print('Shopping Summary \nFull name: {} \nTotal Product: {} \nSub Total: {:.2f} \nDiscount Amount: {:.2f} \nFinal Total: {:.2f} \nChange: {:.2f} \nPaid: {}'.format(full_name,total_product,sub_total,discount_amount,final_total,change,cart["paid"]))