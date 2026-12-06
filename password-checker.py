user_name=input("Enter username ")
pass_word=input("Enter Password ")

# print("your username is "+user_name + " your password is: "+len(pass_word)*"*" + 
# " and length of your password is " +str(len(pass_word)))


print(f"hi your username is {user_name} and your password is {'*' * len(pass_word)} and the length of your password is {len(pass_word)}")