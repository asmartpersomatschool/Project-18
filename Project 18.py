#Write a program to check the age entered by the user is correct or not. If there is some error in the value of age entered. And check that the age entered by the user is even or odd. If above 21, adult, between 13-19 teen, and between 0-12 kid.
try:
    age = int(input("Enter your age: "))
    if age < 0:
        print("Error: Age cannot be negative.")
    else:
        print(f"Age is {'even' if age % 2 == 0 else 'odd'}.")
        if age > 21:
            print("Category: Adult")
        elif 13 <= age <= 19:
            print("Category: Teen")
        else:
            print("Category: Kid")
except ValueError:
    print("Error: Invalid input. Please enter a valid number for age.")