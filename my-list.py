li=[1,2,99,34]
print(li)

#li2=li
li2=li.copy()
#we should use li[:] to point the new list to a different memory location
#we can also use li.copy()
li[0]=35
print(li)

print(li2)

print(id(li))
print(id(li2))