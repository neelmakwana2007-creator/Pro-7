import datetime
import time
import math
import random
import string
import uuid
import importlib
import file_ops


def datetime_menu():
    while True:
        print("\nDatetime and Time Operations:")
        print("1. Display current date and time")
        print("2. Calculate difference between two dates/times")
        print("3. Format date into custom format")
        print("4. Stopwatch")
        print("5. Countdown Timer")
        print("6. Back to Main Menu")
        ch = input("Enter your choice: ")

        if ch == "1":
            now = datetime.datetime.now()
            print("Current Date and Time:", now.strftime("%Y-%m-%d %H:%M:%S"))
        elif ch == "2":
            d1 = input("Enter the first date (YYYY-MM-DD): ")
            d2 = input("Enter the second date (YYYY-MM-DD): ")
            date1 = datetime.datetime.strptime(d1, "%Y-%m-%d")
            date2 = datetime.datetime.strptime(d2, "%Y-%m-%d")
            diff = date2 - date1
            print("Difference:", abs(diff.days), "days")
        elif ch == "3":
            d = input("Enter date (YYYY-MM-DD): ")
            fmt = input("Enter format (e.g. %d/%m/%Y or %B %d, %Y): ")
            dt = datetime.datetime.strptime(d, "%Y-%m-%d")
            print("Formatted Date:", dt.strftime(fmt))
        elif ch == "4":
            input("Press Enter to start stopwatch")
            start = time.time()
            input("Press Enter to stop stopwatc")
            end = time.time()
            print("Elapsed Time:", round(end - start, 2), "seconds")
        elif ch == "5":
            sec = int(input("Enter seconds: "))
            while sec > 0:
                print(sec)
                time.sleep(1)
                sec = sec - 1
            print("Time is up")
        elif ch == "6":
            break
        else:
            print("Invalid choice")
        print("=" * 35)


def math_menu():            #use Ai
    while True:
        print("\nMathematical Operations:")
        print("1. Calculate Factorial")
        print("2. Solve Compound Interest")
        print("3. Trigonometric Calculations")
        print("4. Area of Geometric Shapes")
        print("5. Back to Main Menu")
        ch = input("Enter your choice: ")

        if ch == "1":
            n = int(input("Enter a number: "))
            print("Factorial:", math.factorial(n))
        elif ch == "2":
            p = float(input("Enter principal amount: "))
            r = float(input("Enter rate of interest (in %): "))
            t = float(input("Enter time (in years): "))
            amount = p * (1 + r / 100) ** t
            print("Compound Interest:", round(amount, 2))
        elif ch == "3":
            deg = float(input("Enter angle in degrees: "))
            rad = math.radians(deg)
            print("sin:", math.sin(rad), "cos:", math.cos(rad), "tan:", math.tan(rad))
        elif ch == "4":
            shape = input("Shape (circle/rectangle/triangle): ").lower()
            if shape == "circle":
                r = float(input("Radius: "))
                print("Area:", math.pi * r * r)
            elif shape == "rectangle":
                l = float(input("Length: "))
                w = float(input("Width: "))
                print("Area:", l * w)
            elif shape == "triangle":
                b = float(input("Base: "))
                h = float(input("Height: "))
                print("Area:", 0.5 * b * h)
        elif ch == "5":
            break
        print("=" * 35)


def random_menu():          #use AI
    while True:
        print("\nRandom Data Generation:")
        print("1. Generate Random Number")
        print("2. Generate Random List")
        print("3. Create Random Password")
        print("4. Generate Random OTP")
        print("5. Back to Main Menu")
        ch = input("Enter your choice: ")

        if ch == "1":
            a = int(input("Start: "))
            b = int(input("End: "))
            print("Random Number:", random.randint(a, b))
        elif ch == "2":
            n = int(input("How many numbers: "))
            nums = []
            for i in range(n):
                nums.append(random.randint(1, 100))
            print("Random List:", nums)
        elif ch == "3":
            length = int(input("Enter password length: "))
            chars = string.ascii_letters + string.digits + "@#$%"
            pwd = ""
            for i in range(length):
                pwd = pwd + random.choice(chars)
            print("Generated Password:", pwd)
        elif ch == "4":
            digits = int(input("OTP length (e.g. 6): "))
            otp = ""
            for i in range(digits):
                otp = otp + random.choice(string.digits)
            print("Generated OTP:", otp)
        elif ch == "5":
            break
        print("=" * 35)


def file_menu():
    while True:
        print("\nFile Operations:")
        print("1. Create a new file")
        print("2. Write to a file")
        print("3. Read from a file")
        print("4. Append to a file")
        print("5. Back to Main Menu")
        ch = input("Enter your choice: ")

        if ch == "1":
            name = input("Enter file name: ")
            file_ops.create_file(name)
        elif ch == "2":
            name = input("Enter file name: ")
            data = input("Enter data to write: ")
            file_ops.write_file(name, data)
        elif ch == "3":
            name = input("Enter file name: ")
            file_ops.read_file(name)
        elif ch == "4":
            name = input("Enter file name: ")
            data = input("Enter data to append: ")
            file_ops.append_file(name, data)
        elif ch == "5":
            break
        print("=" * 35)


def main():
    while True:
        print("=" * 35)
        print("Welcome to Multi-Utility Toolkit")
        print("=" * 35)
        print("Choose an option:")
        print("1. Datetime and Time Operations")
        print("2. Mathematical Operations")
        print("3. Random Data Generation")
        print("4. Generate Unique Identifiers (UUID)")
        print("5. File Operations (Custom Module)")
        print("6. Explore Module Attributes (dir())")
        print("7. Exit")
        print("=" * 35)
        choice = input("Enter your choice: ")

        if choice == "1":
            datetime_menu()
        elif choice == "2":
            math_menu()
        elif choice == "3":
            random_menu()
        elif choice == "4":
            print("\nGenerated UUID:", uuid.uuid4())
        elif choice == "5":
            file_menu()
        elif choice == "6":
            mod_name = input("Enter module name to explore: ")
            try:
                mod = importlib.import_module(mod_name)
                print("Available Attributes in", mod_name, "module:")
                print(dir(mod))
            except ModuleNotFoundError:
                print("Module not found")
        elif choice == "7":
            print("=" * 35)
            print("Thank you for using the Multi-Utility Toolkit")
            print("=" * 35)
            break
        else:
            print("Invalid choice")


main()
