# lists

# l =[10,50,6,44]
# print(l)
# print(type(l))
# print(l[0])
# print(l[1])
# print(l[2])

# l2 =[10,50,6,44,"vani",True]
# print(l2)
# print(type(l2))
# print(l2[0])
# print(l2[1])
# print(l2[2])
# print(l2[3])
# print(l2[4])
# print(l2[5])
# -ve indexing
# l =[10,50,6,44]
# print(l[-2])
# print(l[len(l)-2])# converting -ve index to +ve
# print(l[4-2])
# print(l[2])
# if 7 in l: 
#     print("yes")
# else:
#     print("no")    
# if "6" in l: # here 6 as string will not found in the list  same thing apply for string as well!
#     print("yes")
# else:
#     print("no")

# marks = [3,5,9,6,4]
# print(marks)
# print(marks[:])
# print(marks[1:])
# print(marks[:4])
# print(marks[2:5])
# print(marks[1:5:2]) # for jump index

#list comprehension
# lst = [i for i in range (9)] # on the spot list bnana
# print(lst)
# lst1 = [i*i for i in range (10)  if i % 2 ==0]
# print(lst1)
# lst = [i*i for i in range (9)] # on the spot list bnana
# print(lst)  

# list methods
# l = [2,4,6,8]
# print(l)
# l.append (10)
# print(l)

# h = [ 11, 24,5,7, 45, 20,2]
# h.sort() # by default ascending order
# h.sort(reverse = True)  # for decreasing order
# print(h)

l = [9,4,6,2,20]
# l.reverse()
# print(l.index(6))
# print(l.index(20))
# print(l.index(2))

# y = [9,4,6,2,20,2]
# print(y.count(2))

# y = [9,4,6,2,20,2]
# newlist = y.copy()
# print(newlist)

# colors = ["red","yellow","green"]
# colors.insert(1,"blue")
# print(colors)


# a= [1,3,5,7,9]
# b= [2,4,6,8,0]
# c=a+b  # new list generates without any chaange in a 
# print(c)
# # a.extend(b)
# # print(a)

#TUPLES 
# tuple = (1,2,3,4,5)
# print(type(tuple))
# print(tuple[0])
# print(tuple[1])
# print(tuple[2])
# print(tuple[3])
# if 5 in tuple:
#     print("yes it is present")
# else:
#     print("not")    

# numbers = (8,18,28,38,48,58,68,78,88,98,108) 
# print(numbers[3:7])   
# print(numbers[-7:-2])  

# countries = ("spain","italy","india","england","germany")
# temp = list(countries)
# temp.append("russia") #add item
# temp.pop(3)  # remove item
# temp[2] = "finland" #change item
# countries = tuple(temp)
# print(countries)

# t1 = (2,4,6,8)
# t2 = (1,3,5,7)
# t3 = t1 + t2
# print(t3)

# tup = (1,2,3,1,5,7,1,8,9,1)
# print(tup.count(1))

# tuple1 = (0,1,2,3,1,2,3,1,3,2,3)
# # res = tuple1.index(3)
# # res = tuple1.index(3,4,8)
# res = len(tuple1)
# print ('count of 3 in tuple is : ',res)

#f-string 

# letter = "hey my name is {} and i'm from {}"
# name="vanshika"
# country = "India"
# print(letter.format(name,country)) #string formatting
# print(f"Hey my name is {name} and im from {country}")
# print(f"Hey my name is {{name}} and im from {{country}}") # to get this only without poping the values

# txt = "for only{price:.2f}dollars "
#  print(txt.format(price = 49.0999))
# price = 49.09999
# txt1 = f"for only{price:.2f}dollars"

# print(txt1)


# docstring in python
def square(n):
    '''takes in a number n , returns the square of n'''
    print(n**2)
square(5)  
print(square.__doc__)  

#recursion in python

def  factorial(n):
    if(n==0 or n==1):
        return 1
    else:
        return n * factorial(n-1)
print(factorial(5)) 


#fibonacci series by recusion 

def fibonacci(n):
    if (n==0 or n==1):
        return 1
    else:
        return  fibonacci(n-1) + fibonacci(n-2)   # recursive approach
print(fibonacci(6))