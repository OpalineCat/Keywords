#break

a = input("Enter a text")
b = input("Enter the letter you want to find")

for i in a:
    if(i == b):
        print(b , " is found.")
        break
    else:
        print(b , " is not found")


#continue

for i in range(1,15):
    if(i == 7):
        continue
    print(i)


#pass

for i in range(1,15):
    if(i == 7):
        pass
    print(i)

'''
Recursion Function - a function that is called inside the same function, provided a base condition is  provided

''' 

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)
    

num = int(input("Enter a number"))

if(num < 0):
    print("Factorial does not exist for negative numbers")
else:
    print(f"If factorial of  {num} is {factorial(num)}")