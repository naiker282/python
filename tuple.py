my_typle = ("Apple", "Banana", "Orange", "TEst", "Test2") #packing
 
# my_list =list(my_typle)

# my_list[1] = "Manago"

# my_typle = tuple(my_list)

# print(my_typle)


#unpacking

(name1, name2, *name3) = my_typle

print(name1, " ", name2, " ", name3)
