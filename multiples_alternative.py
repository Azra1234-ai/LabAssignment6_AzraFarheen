def print_multiples_while(n):
    i = 1
    while i <= 10:
        print(n * i)
        i += 1
    return

# TAKE INPUT FROM USER
number = int(input("Enter a number: "))

# CALL THE FUNCTION
print_multiples_while(number)