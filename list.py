# access list item
my_list = [1, "hello", 3.14, "Orage"]

# print(len(my_list))

#list comprehension
# [print(x) for x in my_list]

# for i in range(len(my_list)):
#     if (my_list[i] == "hello"):
#         break
#     print(my_list[i])
    
    
# for item in my_list:
#     print(item)    




# print(my_list[-1])

# print(my_list[:3])

# for i in my_list:
#     print("\n ",i)
    

# change value of the list
#thislist = ["apple", "banana", "cherry", "snow"]
# thislist[1] = "new-banana"


# thislist[1:3] = ["tes1", "test2"]

# # thislist.insert(1, "new-new-banna")

# print(thislist)   


# thislist.append("appedb")

# print(thislist)

# thislist.insert(-1, "insert")

# print(thislist)

thislist = ["Applw","Banana","apple"]
fruit = ["cherry", "snow"]

thislist.extend(fruit)

print(thislist)


# thislist.remove("banana")

# print(thislist)

# # remove specific in dex
# thislist.pop(1)

# print(thislist)

# del thislist(1)

# thislist.sort(key = str.lower)

#thislist.sort(reverse=True)


thislist.reverse()
print(thislist)
