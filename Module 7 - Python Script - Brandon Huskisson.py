# This function compares variable x to variable y to determine if x is greater than or less than y.
def greater_than(x, y):
    if x > y:
        return True
    else:
        return False

# These 2 variables are passed into the greater_than function for the 1st comparison.
a = 2
b = 3

# The variable "result" stores the result of the comparison that takes place in the greater_than function.
result = greater_than(a, b)

# This line of code displays the result of the 1st comparison from the greater_than function.
print("The statement " + str(a) + " is greater than " + str(b) + " is " + str(result))

# These 2 variables are passed into the greater_than function for the 2nd comparison.
a = 10
b = 6

# The variable "result" stores the result from the comparison of the new variable values.
result = greater_than(a, b)

# This line of code displays the result of the 2nd comparison from the greater_than function.
print("The statement " + str(a) + " is greater than " + str(b) + " is " + str(result))
