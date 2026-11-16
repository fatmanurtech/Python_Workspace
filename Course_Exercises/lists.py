my_list = [1,2,3]
my_list = ['STRING', 100, 23.2]
print(len(my_list))
mylist = ['one', 'two', 'three'] 
print(mylist[0])
print(mylist[1:])
anotherlist = ['four', 'five']
newlist = mylist + anotherlist 
print(newlist)
newlist[0] = 'ONE ALL CAPS'
print(newlist)
newlist.append('six')
print(newlist)
newlist.append('seven')
print(newlist)
newlist.pop()
print(newlist)
popped_item = newlist.pop()
print(popped_item)
print(newlist)
newlist.pop(0)
print(newlist)
new_list = ['a', 'e', 'x','b', 'c' ]
num_list = [4,1,8,3]
new_list.sort()
print(new_list)
my_sorted_list = new_list.sort()
print(my_sorted_list)
print(type(my_sorted_list))
new_list.sort()
my_sorted_list = new_list
num_list.sort()
print(num_list)
num_list.reverse()
print(num_list)

my_list = [0, 0, 0]
print(my_list)

my_list = [0] * 3
print(my_list)

print(sorted(new_list))