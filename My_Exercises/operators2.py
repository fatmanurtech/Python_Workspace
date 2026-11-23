#Exercise 2

unit_price = 85
quantity = 4
stock = 6

customer_budget = 375
free_shipping_minimum = 350
max_quantity_per_order = 5

order_total = unit_price * quantity
print(order_total)

print(customer_budget >= order_total)
print(order_total >= free_shipping_minimum)
print(quantity < stock)
print(quantity == stock)
print(quantity > max_quantity_per_order)
print(order_total != customer_budget)

