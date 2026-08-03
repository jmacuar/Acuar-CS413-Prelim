# Task 4-5.1
# Open IDLE in interpreter mode. Type each of the following, one after
# the other, and observe what happens. List down all the errors generated.

# ---------------------------------------------------------------------
# >>> print"Hello World"
# ---------------------------------------------------------------------
# Result: SyntaxError: Missing parentheses in call to 'print'
# Explanation: In Python 3, print is a function and must be called
# using parentheses. Writing print"Hello World" without () is invalid
# syntax.

# ---------------------------------------------------------------------
# >>> print("Hello World");
# ---------------------------------------------------------------------
# Result: No error. Output -> Hello World
# Explanation: The semicolon at the end is unnecessary in Python but
# does not cause an error; it is simply ignored.

# ---------------------------------------------------------------------
# >>> Print("Hello World")
# ---------------------------------------------------------------------
# Result: NameError: name 'Print' is not defined
# Explanation: Python is case-sensitive. The built-in function is
# named print (lowercase). Print with a capital P does not exist.

# ---------------------------------------------------------------------
# >>> print("Hel World")
# ---------------------------------------------------------------------
# Result: No error. Output -> Hel World
# Explanation: This runs successfully. "Hel World" is just a typo
# inside the string itself, not a programming error.

# ---------------------------------------------------------------------
# >>> prin(Hello World
# ---------------------------------------------------------------------
# Result: SyntaxError: invalid syntax
# Explanation: Several problems at once -
#   1. "prin" is misspelled (should be "print").
#   2. Hello World is not enclosed in quotation marks, so Python
#      does not recognize it as a string.
#   3. The closing parenthesis ")" is missing.


# Demonstration of the corrected/working versions:
print("Hello World")   # from line 2 (works)
print("Hello World")   # from line 4 (works, semicolon removed)
print("Hel World")     # from line 6 (works as written)
