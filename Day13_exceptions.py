try:
    x = int(input("Enter integer: "))
    print("You entered", x)
    print("10/x =", 10/x)

except ValueError:
    print("That's not an integer")

except ZeroDivisionError:
    print("Cannot divide by zero")

finally:
    print("Done") 



