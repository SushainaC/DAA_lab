#1.	Write a program to check if a number is even or odd?
'''n=int(input("Enter a number: "))
if n % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")'''
#2.	Create a python function that written the square of numbers?
'''def square(n):
    return n * n
num = int(input("Enter a number: "))
print("Square of the number is: ", square(num))'''
#3.	Write a program to find the largest of 3 numbers?
'''a = int(input("Enter the number: "))
b = int(input("Enter the number: "))
c = int(input("Enter the number: "))
if a>=b and a>=c:
    print("Largest number is: ", a)
elif b>=a and b>=c:
    print("Largest number is: ", b)
else:
    print("Largest number is: ", c)'''
#4.	Write a python program to calculate the sum of all the elements in the list?
'''numbers = [10, 20, 30, 40, 50]

total = 0
for i in numbers:
    total += i

print("Sum of all elements in the list is: ", total)'''
#5.	Write a python program to reverse a string?
'''s = input("Enter a string: ")
rev =""
for i in s:
    rev = i + rev
print("Reversed string is:", rev)'''
#6.	Write a program to check if a given word is palindrome?
'''w = input("Enter a word: ")
rev = w[::-1]
if w == rev:
    print("The word is palindrome")
else:
    print("The word is not a palindrome")'''
#7.	Write a program to find the factorial of a number using recursion?
'''def fact(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fact(n-1)
    
num = int(input("Enter a number: "))
print("Factorial of the number is:", fact(num))'''
#8.	Write a program to check if the given number is a prime number?
'''n = int(input("Enter a number: "))
if n <=1:
    print("Not a Prime Number")
else:
    for i in range(2, n):
        if n % i == 0:
            print("Not a Prime Number")
            break
    else:
        print("Prime Number")'''
#9.	Write a program for sequential search?
'''list1 = [10, 20, 30, 40, 50]
key = int(input("Enter the element to search: "))
found = False
for i in range(len(list1)):
    if list1[i] == key:
        print("Element found at position: ", i + 1)
        found = True
        break
if not found:
    print("Element not found")'''
#Bubble sort
'''def bubble_sort(arr):
    n=len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j]>arr[j+1]:
                arr[j], arr[j+1]=arr[j+1], arr[j]
arr=[64, 34, 25, 12, 22, 11, 90]
bubble_sort(arr)
print("Sorted array:",arr)'''
# SELECTION SORT
'''def selection_sort(arr):
    n=len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if arr[j] < arr[min_idx]:
              min_idx = j
            arr[i], arr[min_idx] = arr[min_idx], arr[i]

arr=[64, 25, 12, 22, 11]
selection_sort(arr)
print("Sorted array:", arr)'''
#SEQUENTIAL SEARCH 
'''def sequential_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i
        return -1
    
arr = [10, 20, 30, 40, 50]
key =45

result= sequential_search(arr,key)
if result != 3:
     print("Element found at index", result)
else:
    print("Element not found")'''    
