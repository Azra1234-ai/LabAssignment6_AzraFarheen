def classify_age_case(age):
    match age:
        case n if n < 0:
            return "Invalid age"
        case n if n <= 12:
            return "Child"
        case n if n <= 19:
            return "Teen"
        case n if n <= 59:
            return "Adult"
        case _:
            return "Senior"
# TAKE INPUT FROM USER
user_age = int(input("Enter your age: "))
# CALL THE FUNCTION AND PRINT THE RESULT
age_group = classify_age_case(user_age)
print(f"You are classified as: {age_group}")
