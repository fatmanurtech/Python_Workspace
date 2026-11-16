my_dict = {'key1':'value1','key2':'value2'}
print(my_dict)
my_dict['key1']
print(my_dict['key1'])
prices_lookup = {'apple':'2.99','oranges':'1.99','milk':'5.80'}
print(prices_lookup['apple'])
d = {'k1':123,'k2':[0,1,2],'k3':{'insideKey':100}}
print(d['k2'])
print(d['k3']['insideKey'])
print(d['k2'][2])
d = {'key1':['a','b','c']}
mylist = d['key1']
print(mylist)
letter = mylist[2]
print(letter)
print(letter.upper())
print(d['key1'][2])
print(d['key1'][2].upper())
d = {'k1':100,'k2':200}
d['k3'] = 300
print(d)
d['k1'] = 'NEW VALUE'
print(d)
d = {'k1':100,'k2':200,'k3':300}
print(d.keys())
print(d.values())
print(d.items())

d = {'k1':[1,2,{'k2':['this is tricky',{'tough':[1,2,['hello']]}]}]}
print(d['k1'][2]['k2'][1]['tough'][2][0])