# python programming
# how to take input and print it

first_number = input("Enter First Input: ")
Second_number = input("Enter Second Number: ")

print(first_number)
print(Second_number)

# Split the input 

first_num1, second_num2, third_num3 = input ("Enter x, y, z values: ").split(",")

print(first_num1)
print(second_num2)
print(third_num3)

# casting the input values
# to integer
first_value = int(input("Enter the first value: "))
Second_value = str(input("Enter Second value: "))
Third_Value = bool(input("Enter third value: "))

print(type(first_value),first_value)
print(type(Second_value),Second_value)
print(type(Third_Value),Third_Value)


# print ("""
# This is a multi-line string.
# It can span multiple lines.
# You can use it for documentation or formatting.
# """)

# # how to commennt in python
# # This is a single-line comment

# '''This is a multi-line comment
# which spans multiple lines.
# It is often used for documentation.'''
