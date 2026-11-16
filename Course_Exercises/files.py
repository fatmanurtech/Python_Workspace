myfile = open('myfile.txt')
print(myfile.read())
print(myfile.read())
print(myfile.seek(0))
contents = myfile.read()
print(contents)
myfile.seek(0)
print(myfile.readlines())
myfile.close()
with open('myfile.txt') as my_new_file:
    contents = my_new_file.read()
    print(contents)

with open('myfile.txt',mode= 'r') as myfile:
   contents = myfile.read()
   print(contents)
# File Locations
import os
print(os.getcwd())

with open('my_new_file.txt',mode='r') as f:
    print(f.read())

with open('my_new_file.txt',mode='a') as f:
    f.write('\nFOUR ON FOURTH')

with open('my_new_file.txt',mode='r') as f:
    print(f.read())

with open('djfdkfhdkf.txt',mode='w') as f:
    f.write('I CREATED THIS FILE!')

with open('djfdkfhdkf.txt',mode='r') as f:
    print(f.read())