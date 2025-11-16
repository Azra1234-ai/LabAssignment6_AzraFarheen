def get_multiples(n):
    multiples_list = []
    for i in range(1, 11):
        multiples_list.append(n * i)
    return multiples_list
def print_multiples(n):
    for i in range(1, 11):
        print(n * i)

# TAKE INPUT FROM USER
number = int(input("Enter a number: "))

# CALL THE FUNCTION
print_multiples(number)