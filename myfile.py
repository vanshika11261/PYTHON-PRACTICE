#sets 

# s= {1,2,3}
# print(type(s))

# n= {1,2,3}
# n.add(4)
# print (n)

# n1 = {1,2,3,4}
# n1.remove(2)
# print(n1)

# n2 = {1,2,3}
# n2.discard(5)
# print(n2)

# n3 = {5,6}
# n3.pop()
# print(n3)


# s1 = {1,2,3}
# s2 = {2,4,5}
# # print(s1.union(s2))
# print(s1.update(s2))

# s3 = {2,4,6,8,0}
# s4 = {1,2,3,4,5}
# print(s3.intersection(s4))
# print(s3.intersection_update(s3))

# cities = {"sre","lucknow","noida","gaziabad"}
# cities1 = {"merrut","rampur","shamli"}
# # cities.update(cities1)
# cities.intersection_update(cities)
# print(cities)

# colors = {"red","green","blue","yellow"}
# colors1 = { "red","pink","yellow","purple"}
# print(colors.symmetric_difference(colors1))


# cities = {"tokya","madrid","berlin","delhi"}
# cities2 = {"souel","kabul","delhi"}
# cities3 = cities.difference(cities2)
# print(cities3)


# c1 = {5,4,3,2,1}
# c2 = {"red","green","yellow"}
# print(c1.isdisjoint(c2))

# c3 = {5,3,1}
# c4 = {2,3,4}
# print(c3.isdisjoint(c4))

# set1 = {"red","green","yellow","blue"}
# set2 = {"purple","white"}
# print(set1.issuperset(set2))
# set3 ={"red","pink"}
# print(set3.issuperset(set1))
# set4 ={"red","yellow"}
# print(set1.issuperset(set4))

# animal = {"dog","cat","rat","horse"}
# pet  = {"dog","cat"}
# print(pet.issubset(animal))

# # checking if item present
# bio= {"vanshi",18,"btech",5.2}
# if "vanshi" in bio :
#     print( "yes, she is there")
# else :
#     print("no")    


#DICTIONARIES

# dic = {
#     "vanshi" : "student",
#     "age" : 21
# }
# print(dic["vanshi"])
# print(dic)

# dict1 = {
#     101 : "vanshi",
#     102 : "tani",
#     103 : "neha",
#     104 : "rahul"
# }
# print(dict1[101])    
# print(dict1[102])    
# print(dict1[103])    
# print(dict1[104])  
# print(dict1.get(105))      # none 

info = { "name": "vanshika","age": 21,"eligible" : True}
# print(info.keys())
# print(info.values())
# # for key in info.keys():
# #     print(info[key])
# for value in info.values():
#     print(value)
print(info.items())
for key,values in info.items():
    print(f"The value corresponding to the key {key} is {values}")


#dictionary methods    

ep1 = { 122: 45, 123:89,567 : 69,670:69}
ep2 = {222:67,566:90}    
# ep1.update(ep2)
# ep1.clear()
# ep1.pop(123)
# ep1.popitem()
del ep1[122]
print(ep1)
