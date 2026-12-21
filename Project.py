import math
print(f"The floor and ceil of 23.45 is: {math.ceil(23.45)} ,  {math.floor(23.45)} , {math.factorial(8)} {math.sqrt(64)}")
x = 10
y = -15

# using copysign function
print('The value of x after copying the sign from y is: ' + str(math.copysign(x, y)))

# using fabs and gcd function
print('Absolute value of -96 and 56 are: ' + str(math.fabs(-96)) + ', ' + str(math.fabs(56)))

print('The GCD of 24 and 56 : ' + str(math.gcd(24, 56)))