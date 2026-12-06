li=[1,2,3,4]
print(li)

li1=[1,2,True,'samples']

#List is mutable
li1[2]=False
print(li1)

my_str='hello string'
#my_str2=my_str[1]='o'
print(my_str)

print(my_str[0:4:2])


li2=li1[:]

print(li2)


my_list=[1,2,3,4,5]
print(my_list[0:-1:2])

my_list.append(8)

print(my_list)

#my_list.clear()

print(my_list)

my_list.remove(5)

print(my_list)
#######################
new_list=[1,2,2,3,4,5,1]

print(new_list.count(2))

print(new_list.index(5))


######List Unpacking######

a,b,c, *other,x,z=['a','b','c',1,2,3,'f']
print(a)
print(b)
print(c)
print(other)
print(x)
print(z)


