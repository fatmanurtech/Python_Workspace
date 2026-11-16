# if, elif, else statement

hungry = True
if hungry:
    print('FEED ME')
hungry = False
if hungry:
    print('FEED ME')
else:
    print("Im not hungry")

hungry = False
if hungry == True:
    print('FEED ME')
else:
    print("Im not hungry")

loc = 'Bank'
if loc == 'Auto Shop':
    print("Cars are cool!")
elif loc == 'Bank':
    print("Money is cool!")
elif loc == 'Store':
    ("Welcome to the store!")
else:
    print("I do not know much.")

name = 'Sammy'
if name == 'Frankie!':
    print("Hello Frankie!")
elif name == 'Sammy':
    print("Hello Sammy!")
else:
    print("What is your name?")

# for loops

mylist = [1,2,3,4,5,6,7,8,9,10]
for num in mylist:
    print(num)
mylist = [1,2,3,4,5,6,7,8,9,10]
for num in mylist:
    print('hello')
    mylist = [1,2,3,4,5,6,7,8,9,10]
for num in mylist:
    # Check for even
    if num % 2 == 0:
      print(num)
    else:
        print(f'Odd Number: {num}')

list_sum = 0
for num in mylist:
    list_sum = list_sum + num
    print(list_sum)
print(list_sum) 


mystring = 'Hello World'
for letter in mystring:
    print(letter)

for _ in 'Hello World':
    print('Cool!')

tup =(1,2,3)
for item in tup:
    print(item)

mylist = [(1,2),(3,4),(5,6),(7,8)]
print(len(mylist))

for item in mylist:
    print(item)

for (a,b) in mylist:
    print(a)
    print(b)

for a,b in mylist:
    print(a)

mylist = [(1,2,3),(5,6,7),(8,9,10)]
for item in mylist:
    print(item)
for a,b,c in mylist:
    print(b)

d = {'k1':1, 'k2':2, 'k3':3}
for item in d.items():
    print(item)

for item in d:
    print(item)

for item in d.values():
    print(item)

for key,value in d.items():
    print(value)
for value in d.values():
    print(value)

# while loops

x = 0
while x < 5:
    print(f'The current value of x is {x}')
    x = x + 1
    x += 1
else:
    print("X IS NOT LESS THAN 5")

x = [1,2,3]
for item in x:
    pass
print('end of my script')

mystring = 'Sammy'
for letter in mystring:
    if letter == 'a':
        continue
    print(letter)
for letter in mystring:
    if letter == 'a':
        break
    print(letter)

x = 0

while x < 5:
    if x == 2:
        break
    print(x)
    x+=1

# useful operators

mylist = [1,2,3]
for num in range(0,11,2):
    print(num)

print(list(range(0,11,2)))

index_count = 0
for letter in 'abcde':
    print('At index {} the letter is {}'.format(index_count,letter))
    index_count += 1

index_count = 0
word = 'abcde'
for letter in word:
    print(word[index_count])
    index_count += 1

word = 'abcde'
for item in enumerate(word):
      print(item)

word = 'abcde'
for index,letter in enumerate(word):
    print(index)
    print(letter)
    print('\n')

mylist1 = [1,2,3,4,5]
mylist2 = ['a','b','c']
mylist3 = [100,200,300,]
print(zip(mylist1,mylist2))

for item in zip(mylist1,mylist2,mylist3):
    print(item)

print(list(zip(mylist1,mylist2,mylist3)))

for a,b,c in zip(mylist1,mylist2,mylist3):
    print(b)

print('x' in [1,2,3])
print('x' in ['x','y','z'])
print('a' in 'a world')
print('mykey' in {'mykey':345})
print('a' in 'a world')
d = {'mykey':345}
print(345 in d.values())

mylist = [10,20,30,40,100]
print(min(mylist))
print(max(mylist))

from random import shuffle
mylist = [1,2,3,4,5,6,7,8,9,10]
shuffle(mylist)
print(mylist)
random_list = shuffle(mylist)
print(type(random_list))
print(mylist)

from random import randint
print(randint(0,100))
mynum = randint(0,100)
print(mynum)

result = input('Enter a number here: ')
print(result)
print(type(result))

print(float(result))
print(int(result))

# list comprehensions

mystring = 'hello'
mylist = []
for letter in mystring:
    mylist.append(letter)
print(mylist)

mylist = [letter for letter in mystring]
print(mylist)

mylist = [x for x in 'word']
print(mylist)

mylist = [x for x in range(0,11)]
print(mylist)

mylist = [num** 2 for num in range(0,11)]
print(mylist)
mylist = [x for x in range(0,11) if x%2==0]
print(mylist)

celcius = [0,10,20,34.5]
fahrenheit = [((9/5)*temp + 32) for temp in celcius]
print(fahrenheit)

fahrenheit = []
for temp in celcius:
    fahrenheit.append((9/5)*temp + 32)
print(fahrenheit)

results = [x if x%2==0 else 'ODD' for x in range(0,11)]
print(results)

mylist = []
for x in [2,4,6]:
    for y in [100,200,300]:
        mylist.append(x*y)
print(mylist)

mylist = [x*y for x  in [2,4,6]  for  y in [100,200,300]]
print(mylist)