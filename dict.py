
dic_1={1:'a',2:'b'}

print(dic_1)

print(type(dic_1))

dic_2={
    'a':[1,2,3],
    'b':[4,5,6]
}

print(dic_2)

# list also can have one or more dictionaries

li2=[
    {1:'a',2:'b'},{3:'c',4:'d'}
]

print(li2)

#Dictionaries require unique keys because you look up elements by key (dict[key]).
#Lists do not care about duplicate values/dictionaries because you look up elements by their ordered index (list[index]).