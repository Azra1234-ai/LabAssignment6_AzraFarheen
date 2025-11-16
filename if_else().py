def classify_age(age):
    if age >= 0:
        if age <= 12:
            return "Child"
        elif age <= 19:
            return "Teen"
        elif age <= 59:
            return "Adult"
        else:
            return "Senior"
    else:
        return "Invalid age"
# Example usage
age = 25
category = classify_age(age)
print(f"The age {age} falls into the category: {category}")



