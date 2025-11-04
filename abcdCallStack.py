```python
def a():  # Main function that calls other functions in a specific order
    print('a() starts')  # Print a message to indicate the start of function a
    spam = 42  # Initialize a variable named spam with value 42
    b()  # Call function b, which will execute its code and then return
    d()  # Call function d, which will execute its code and then return
    print('a() returns')  # Print a message to indicate the end of function a

def b():  # Function b, which calls function c before returning
    print('b() starts')  # Print a message to indicate the start of function b
    spam = 101  # Initialize a variable named spam with value 101
    c()  # Call function c, which will execute its code and then return
    print('b() returns')  # Print a message to indicate the end of function b

def c():  # Function c, which simply prints a message and returns
    print('c() starts')  # Print a message to indicate the start of function c
    print('c() returns')  # Print a message to indicate the end of function c

def d():  # Function d, which simply prints a message and returns
    print('d() starts')  # Print a message to indicate the start of function d
    print('d() returns')  # Print a message to indicate the end of function d

a()  # Call the main function a to start the execution of the program
```