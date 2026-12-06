from functools import reduce
my_list=[1,2,3,4]
def my_reduce(acc,item):
    return acc+item

print(reduce(my_reduce,my_list,0))