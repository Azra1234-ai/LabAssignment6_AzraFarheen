def sum_to_n_while(n):
    total = 0
    i = 1
    while i <= n:
        total += i
        i += 1
    return total
# Call the function and print result
print(sum_to_n_while(10))
