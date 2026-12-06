my_list=[3,5,9,12]
def multiple_int(numbers_pass):
    return numbers_pass*3

print(list(map(multiple_int,my_list)))
print(my_list)

#Filter

def my_filter(item):
    return item%2==0

print(list(filter(my_filter,my_list)))