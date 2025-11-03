num = int(input("Enter a number: "))

original_num = num

digits = len(str(num))

armstrong_sum = 0

while num > 0:
    digit = num % 10
    armstrong_sum += digit ** digits
    num //= 10

if armstrong_sum == original_num:
    print(f"{original_num} is an Armstrong number.")
else:
    print(f"{original_num} is NOT an Armstrong number.")
