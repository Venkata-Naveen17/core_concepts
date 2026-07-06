#1. use map() with a lambda to add 5 to every element of
# the following nested list[[1,2],[3,4],[5,6]]
data = [[1, 2], [3, 4], [5, 6]]
result = list(map(lambda sub: list(map(lambda x: x + 5, sub)), data))
print(result)
'''[[6, 7], [8, 9], [10, 11]]'''

#2. Given a dictionary: d = {"apple": 100, "banana": 40, "cherry": 150}.
# Use filter() to keep only the keys whose values are greater than 50.
d = {"apple": 100, "banana": 40, "cherry": 150}
result = list(filter(lambda key: d[key] > 50, d))
print(result)
'''['apple', 'cherry']'''

#3.  Use functools.reduce() with a lambda to find the largest number from a given list Dynamically.
from functools import reduce
nums = [10, 45, 2, 99, 23]
result = reduce(lambda a, b: a if a > b else b, nums)
print(result)
'''99'''

#4.  What happens if the lambda passed to reduce() accepts
# only one parameter or three parameters? Explain the output or error.
#(case 1: one parameter)
'''reduce(lambda x: x, [1,2,3])
TypeError: takes 1 argument but 2 given
#(case 2: 3 parameters)
reduce(lambda x, y, z: x+y+z, [1,2,3])
TypeError: takes 3 arguments but 2 given
'''
#5.  Use map() on a string to convert each character into its ASCII value(using ord()).
# Print the result list.
s = "ABC"
result = list(map(lambda ch: ord(ch), s))
print(result)
'''[65, 66, 67]'''

#6.  Use filter() to remove all vowels from a string and print the final string.
s = "pythonprogramming"
result = "".join(filter(lambda ch: ch.lower() not in "aeiou", s))
print(result)
'''pythnprgrmmng'''

#7.  Use reduce() to concatenate a list of characters into a single string.
# Example input: ['P', 'y', 't', 'h', 'o', 'n'].
from functools import reduce
chars = ['P', 'y', 't', 'h', 'o', 'n']
result = reduce(lambda a, b: a + b, chars)
print(result)
'''P + y → Py
Py + t → Pyt
Pyt + h → Pyth
Pyth + o → Pytho
Pytho + n → Python
python'''

#8.Given a list of integers, use map() with id() to print the memory address of each element.
# Example: [10, 350, 10, 350, 20] — explain why some addresses repeat.
nums = [10, 350, 10, 350, 20]
result = list(map(lambda x: id(x), nums))
print(result)
'''[1407..., 1408..., 1407..., 1409..., 1410...]'''

#9.  Explain the difference between:
# map(str, [1, 2, 3])
# map(lambda x: str(x), [1, 2, 3])
# Which one is faster and why?
list(map(str, [1,2,3]))
list(map(lambda x: str(x), [1,2,3]))
'''['1', '2', '3']'''

#10.  Given a list of numbers:
# [5, 10, 15, 20, 25, 30]
# Perform the following in a single pipeline:
# • Use map() to square each number
# • Use filter() to keep only numbers divisible by 5
# • Use reduce() to calculate the sum of remaining number
from functools import reduce
nums = [5, 10, 15, 20, 25, 30]
result = reduce(
    lambda a, b: a + b,
    filter(
        lambda x: x % 5 == 0,
        map(lambda x: x**2, nums)
    )
)
print(result)
'''
# step-by-step
#Step 1: map (square)
[25, 100, 225, 400, 625, 900]
#Step 2: filter (divisible by 5)
All remain same
#Step 3: reduce (sum)
25 + 100 + 225 + 400 + 625 + 900 = 2275
✅ Output : 2275'''