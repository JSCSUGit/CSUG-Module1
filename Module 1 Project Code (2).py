
#Sum & Difference of num_1 & num_2
print ("Part 1: Sum & Difference of 2 numbers")
print()
num_1 = int(input('Enter an integer:\n'))
num_2 = int(input('Enter a 2nd integer:\n'))
print()
print ("The sum is",num_1 + num_2)
if num_1 > num_2:
    print ("The difference is", num_1 - num_2)
else:
    print ("The difference is", num_2 - num_1)
print()

#Product and Quotient of num_1 & num_2
print ("Part 2: Product & Quotient of 2 numbers")
print()
num_1 = int(input('Enter an integer:\n'))
num_2 = int(input('Enter a 2nd integer:\n'))
print()
print ("The product is",num_1 * num_2)
if num_2 == 0:
    print ("Division by 0 is not allowed")
else:
    print ("The quotient is", num_1 / num_2)
print()

