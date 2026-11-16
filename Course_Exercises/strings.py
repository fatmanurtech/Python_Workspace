# Introduction to strings

print('hello')
print("hello world")
print('this is also a string')
print("I'm going to run")
print('hello \nworld')
print('hello \tworld')
print(len('hello'))
print('I am')
print(len('I am'))

# String indexing

mystring = "Hello World"
print(mystring)
print(mystring[0])
print(mystring[8])
print(mystring[9])
print(mystring[-2])

# String slicing

mystring = 'abcdefghijk'
print(mystring)
print(mystring[2])
print(mystring[2:])
print(mystring[:3])
print(mystring[3:6])
print(mystring[1:3])
print(mystring[::])
print(mystring[::2])
print(mystring[::3])
print(mystring[2:7:2])
print(mystring[::-1])

# String properties and methods

name = "Sam"
print(name)
last_letters = name[1:]
print(last_letters)
print('P' + last_letters)
x = 'Hello World'
print(x + " it is beautiful outside!")
x = x + " it is beautiful outside!"
print(x)
letter = 'z'
print(letter * 10)
print(2 + 3)
print('2' + '3')
print(type(2))
print(type('2'))
x = 'Hello World'
print(x.upper())
print(x.lower())
print(x)
print(x.split())
x = 'Hi this is a string'
print(x.split())
print(x.split('i'))

# String Formatting for Printing

print('This is a string {}' .format('INSERTED'))
print('The {} {} {}' .format('fox', 'brown', 'quick'))
print('The {2} {1} {0}' .format('fox', 'brown', 'quick'))
print('The {q} {b} {f}' .format(f = 'fox', b ='brown', q ='quick'))

result = 100/777
print(result)
print("The result was {}".format(result))
print("The result was {r}".format(r = result))
print("The result was {r:1.3f}".format(r = result))
print("The result was {r:10.3f}".format(r = result))
print("The result was {r:1.5f}".format(r = result))
print("The result was {r:10.5f}".format(r = result))
print("The result was {r:10.8f}".format(r = result))

name = "Jose"
print(name)
print('Hello, his name is {}'.format(name))
print(f'Hello, his name is {name}')
name = "Sam"
age = 3
print(f'{name} is {age} years old')