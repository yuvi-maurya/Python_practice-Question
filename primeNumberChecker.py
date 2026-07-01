def primeNumberChecker():
    num = int (input("Enter a number:"))
    isdivided = False

    for i in range (2 , num):
        if (num % i) == 0:
            isdivided = True
            break
    if isdivided == True:
        print(f"{num} is not a prime number.")
    else:
        print(f"{num} is a prime number.")

primeNumberChecker()


def convertDecimalToBinary():
    num = int(input("Enter a Number : "))
    # numberSystem = int(input("Choose a Number System : "))
    numberSystem = 10
    binaryNumber = ""


    quotient = num
    while quotient > 0:
        remainder = str(quotient % numberSystem)
        
        binaryNumber = remainder + binaryNumber

        quotient = quotient // numberSystem
    print(binaryNumber)

# convertDecimalToBinary()

# Write a Program to print digit of a number

def printEachDigit():
    num = int(input("Enter a Number : "))

    quotient = num
    power = 1
    while quotient > 0:
        # print(quotient)
        digit = quotient % 10
        print(digit)
        print(digit * power)
        power = power * 10
        quotient = quotient // 10

# printEachDigit()


# Question 1.  Remove duplicate elements in a list.
# Input = [3,5,6,7,2,3,4,5,7,89,1,5] 
# Output = [3,5,6,7,2,4,89,1]

# Question 2. Check whether a given number exists in the list.
# Input = [3,5,6,7,2,4,89,1], 5
# Output = True, 1

# Question 3.  Calculate the sum of all elements. 
# Input = [3,6,8,9,10,34,67]
# Output = 137

# Question 4. Count the frequency of each element.
# Input = [3,5,6,7,2,3,4,5,7,89,1,5]  
# Output = 3, 2 || 5, 3 || 6 , 1 || 7 , 2 || 2, 1|| 4 , 1|| 89, 1 

# Input = ["Mohan", "Shiv", "Deepa", "Deelip", "Mohan", "Sohan", "Shiv"] 
# Output = Mohan, 2 || Shiv, 2 || Deepa , 1 || Deelip , 1 || Sohan, 1 

# Question 5. Write a program to check the given number in Armstrong Number or Not
# Hint : 153 => 1 ^3 + 5 ^3 + 3 ^ 3 == 153 // Armstrong Hai
# Hint : 1634 => 1 ^4 + 6 ^4 + 3 ^ 4 + 4 ^ 4 == 1634 // Armstrong Hai

# Question 6. Write a program to check the given number in Strong Number or Not
# Hint : 145 => 1! + 4! + 5! == 145 // Strong Number Hai

