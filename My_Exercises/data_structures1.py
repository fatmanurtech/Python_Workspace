# Exercise 1
shopping_list = ["bread","milk","eggs","apples","milk"]
print(len(shopping_list))
print(shopping_list[0] , shopping_list[-1])
shopping_list[1] = "yogurt"
print(shopping_list)
shopping_list.append("cheese")
print(shopping_list)
shopping_list.remove("eggs")
print(shopping_list)
removed_item = shopping_list.pop()
print(removed_item)
print(shopping_list)
quantity_of_milk = shopping_list.count("milk")
print(quantity_of_milk)
shopping_list.sort()
print(shopping_list)
shopping_list.reverse()
print(shopping_list)