for item in 'India':
    print(item)
    
my_dict={
    'name':'john',
    'age': 30,
    'isStudent': True,
    'courses': ['Math','Compuer Science']
}

# this prints only keys
for item in my_dict:
    print(item)

#this gives key value pairs as tuple
for item in my_dict.items():
    print(item)

for item in my_dict.keys():
    print(item)

for item in my_dict.values():
    print(item)

#print sum of the total of the list using iterable
my_list=[1,2,3,4,5,6]

total=0
for item in my_list:
    total=total+item
print(total)
