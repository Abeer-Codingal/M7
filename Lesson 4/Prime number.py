number = int(input("Enter number to be checked :"))

flag = False

if number > 1:
    # check for factors
    for i in range(2, number):
        if (number % i) == 0:
            flag = True
            break

if flag:
    print(number, "is not a prime number")
else:
    print(number, "is a prime number")