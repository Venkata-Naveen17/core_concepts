#1 custom decorator function

'''1) Add Before & After Messages
Create a decorator that prints "Start" before the function execution and "End" after it finishes.
• Expected Output:
o Start
o Hello
o End'''
def custom_decorator(func):
    def wrapper():
        print("Start")
        func()
        print("End")
    return wrapper

@custom_decorator
def say_hello():
    print("Hello")
# Call the function
say_hello()

'''2) Decorator With Input (Parameters) 
Create a decorator that works for a function taking a name as input. It should print "Starting..." 
before greeting the user. 
• Function: def greet(name): print("Hello", name) 
• Expected Output:  
o Starting... 
o Hello Ravi 
o Done '''
def custom_decorator(func):
    def wrapper(name):   # wrapper now accepts parameter
        print("Starting...")
        func(name)       # pass argument to original function
        print("Done")
    return wrapper

@custom_decorator
def greet(name):
    print("Hello", name)
# Call
greet("Ravi")

'''3) Result Doubler 
Create a decorator that captures the value returned by a function and multiplies it by 2 before 
returning it. 
• Example: If the function returns 25, the final output should be 50.'''
def double_result(func):
    def wrapper():
        result = func()
        return result * 2
    return wrapper

@double_result
def get_value():
    return 25
print(get_value())

'''4) Admin Access Check 
Create a decorator that checks a user_role variable. If the role is not "admin", it should print 
"Access Denied" and prevent the function from running. 
• Expected Output: Access Denied (if user is a 'student').'''
def admin_only(func):
    def wrapper(user_role):
        if user_role != "admin":
            print("Access Denied")
            return
        func(user_role)
    return wrapper

@admin_only
def dashboard():
    print("Welcome Admin")
dashboard("student")

'''5) Uppercase Output 
Create a decorator that takes a string returned by a function and converts the entire string to 
uppercase. 
• Function: def get_msg(): return "hello world" 
• Expected Output: HELLO WORLD'''
def uppercase(func):
    def wrapper():
        result = func()
        return result.upper()
    return wrapper

@uppercase
def get_msg():
    return "hello world"
print(get_msg())

'''6) Call Counter 
Create a decorator that tracks how many times a function has been called. It should print the 
count every time the function is executed. 
• Expected Output: * Called 1 time  
o Called 2 times'''
def counter(func):
    count = 0
    def wrapper():
        nonlocal count
        count += 1
        print(f"Called {count} times")
        func()
    return wrapper

@counter
def hello():
    print("Hi")
hello()
hello()

'''7) Prefix ID Decorator 
Create a decorator that adds the prefix "ID: " to any name returned by a function. 
• Function: def get_name(): return "Ravi" 
• Expected Output: ID: Ravi '''
def add_prefix(func):
    def wrapper():
        result = func()
        return "ID: " + result
    return wrapper

@add_prefix
def get_name():
    return "Ravi"
print(get_name())

'''8) The Double Message Wrapper 
Create a decorator that prints "Initializing..." before the function starts and "Cleanup Complete" 
immediately after it finishes. 
• Expected Output: * Initializing...  
o [Function Logic Runs] 
o Cleanup Complete'''
def wrapper_msg(func):
    def inner():
        print("Initializing...")
        func()
        print("Cleanup Complete")
    return inner

@wrapper_msg
def process():
    print("Processing Data")
process()

'''9) Negative Result Blocker 
Create a decorator for a subtraction function. If the final result is a negative number, the 
decorator should return 0 instead. 
• Expected Output: (If result is -5) 0'''
def block_negative(func):
    def wrapper(a, b):
        result = func(a, b)
        if result < 0:
            return 0
        return result
    return wrapper

@block_negative
def subtract(a, b):
    return a - b
print(subtract(5, 10))

'''10) Input Type Validator 
Create a decorator that checks the argument of a function. If the argument is not a string, it 
should print "Error: Invalid Input Type" and not execute the function. 
• Expected Output: Error: Invalid Input Type (if an integer is passed).'''
def validate(func):
    def wrapper(value):
        if not isinstance(value, str):
            print("Error: Invalid Input Type")
            return
        func(value)
    return wrapper

@validate
def print_text(text):
    print(text)
print_text(100)