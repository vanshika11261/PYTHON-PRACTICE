#functions
# def calculateGmean(a,b):
#     Gmean = (a*b)/(a+b)
#     print(Gmean)
# a = 9
# b = 8 
# calculateGmean(a,b)   
# c = 7
# d = 8 
# calculateGmean(c,d)  

# arbitary arguements
  
def average(*numbers):
    print(type(numbers))  # as a tuple
    sum = 0
    for i in numbers:
        sum = sum + i
    print("average is : ", sum / len(numbers))    
average(5,6)    

#return statements
  
def average(*numbers):
    sum = 0
    for i in numbers:
        sum = sum + i
    return sum / len(numbers)
c = average(5,6,7,1)
print(c)    
