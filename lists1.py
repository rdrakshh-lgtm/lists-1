'''day=int(input("enter a day number(1-7):"))
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid day number!")'''

'''def calculator(a, b, operator):
    match operator:
        case '+':
            return a + b
        case '-':
            return a - b
        case '*':
            return a * b
        case '/':
            return a / b if b != 0 else "Division by zero error"
        case _:
            return "Invalid operator"

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
operator = input("Enter an operator (+, -, *, /): ")

result = calculator(a, b, operator)
print(f"Result: {result}")'''

'''command = ("move", 5)  # Example command

match command:
    case ("move", steps):
        print(f"Moving {steps} steps forward")
    case ("stop",):
        print("Stopping the movement")
    case ("jump", height):
        print(f"Jumping to a height of {height}")
    case _:
        print("Unknown command")'''


'''marks = int(input("Enter your marks: "))

match marks:
    case m if m >= 90:
        print("Grade: A")
    case m if 80 <= m < 90:
        print("Grade: B")
    case m if 70 <= m < 80:
        print("Grade: C")
    case m if 60 <= m < 70:
        print("Grade: D")
    case m if m < 60:
        print("Grade: F")
    case _:
        print("Invalid marks")
'''

'''fruit = input("Enter a fruit name: ").lower()

match fruit:
    case "apple":
        print("Apples are red or green.")
    case "banana":
        print("Bananas are yellow.")
    case "orange":
        print("Oranges are orange!")
    case "grape":
        print("Grapes can be purple or green.")
    case _:
        print("Unknown fruit!")'''


'''color = input("Enter a color: ").lower()

match color:
    case "red" | "blue" | "green":
        print("It's a primary color!")
    case "yellow" | "purple" | "orange":
        print("It's a secondary color!")
    case _:
        print("Unknown color!")'''

'''month = int(input("Enter month number (1-12): "))

match month:
    case 1:
        print("January")
    case 2:
        print("February")
    case 3:
        print("March")
    case 4:
        print("April")
    case 5:
        print("May")
    case 6:
        print("June")
    case 7:
        print("July")
    case 8:
        print("August")
    case 9:
        print("September")
    case 10:
        print("October")
    case 11:
        print("november")
    case 12:
        print("december")'''




animal = input("Enter an animal: ").lower()

match animal:
    case "dog":
        print("The dog says: Woof!")
    case "cat":
        print("The cat says: Meow!")
    case "cow":
        print("The cow says: Moo!")
    case "sheep":
        print("The sheep says: Baa!")
    case _:
        print("Unknown animal sound.")