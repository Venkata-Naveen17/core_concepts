#1. Write a custom iterator that prints numbers from 1 to N.
class Numbers:
    def __init__(self, n):
        self.n = n
        self.i = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.i <= self.n:
            x = self.i
            self.i += 1
            return x
        else:
            raise StopIteration

obj = Numbers(5)    #1
for x in obj:       #:
    print(x)        #5

#2. Create an iterator that returns only even numbers from a given list.
class Even:
    def __init__(self,lst):
        self.lst = lst
        self.i = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.i < len(self.lst):
            x = self.lst[self.i]
            self.i += 1

            if x % 2 == 0:
                return x
        raise StopIteration

obj = Even([3,8,5,10,7,12])    #8
for i in obj:                  #10
    print(i)                   #12

#3. Implement an iterator that iterates over a string character by character in reverse order.
class Reverse:
    def __init__(self,s):
        self.s = s
        self.i = len(s)-1

    def __iter__(self):
        return self

    def __next__(self):
        if self.i >= 0:
            ch = self.s[self.i]
            self.i -= 1
            return ch
        else:
            raise StopIteration

obj = Reverse("Python")      # n o h t y p
for x in obj:
    print(x)

#4. Write an iterator that yields elements of a list with their index (don't use enumerate).
class Index:
    def __init__(self,lst):
        self.lst=lst
        self.i=0

    def __iter__(self):
        return self

    def __next__(self):
        if self.i < len(self.lst):
            result=(self.i,self.lst[self.i])
            self.i+=1
            return result
        raise StopIteration

obj=Index(['A','B','C'])     #(0,'A')
for x in obj:                #(1,'B')
    print(x)                 #(2,'C')

#5. Write a generator that yields digits from an integer one by one.
def digits(n):
    for i in str(n):        #4
        yield i             #5
                            #6
for x in digits(4567):      #7
    print(x)

#6. Create a generator that yields cumulative sum of numbers in a list. Example:
#[1,2,3]1, 3, 6
def csum(lst):
    s=0
    for i in lst:    #1
        s=s+i        #3
        yield s      #6

for x in csum([1,2,3]):
    print(x)

#7. Implement a generator that yields vowels from a string.
def vowels(s):
    for ch in s:
        if ch in "aeiouAEIOU":
            yield ch

for x in vowels("Education"):   # E u a i o
    print(x)

#8. Create an iterator that yields words from a sentence one by one.
class Words:
    def __init__(self,s):
        self.words=s.split()
        self.i=0

    def __iter__(self):
        return self

    def __next__(self):
        if self.i < len(self.words):
            x=self.words[self.i]
            self.i+=1
            return x
        raise StopIteration

obj=Words("Python is easy")    #python
for x in obj:                  #is
    print(x)                    #easy

#9. Write an iterator that returns characters at even indices of a string.
class EvenIndex:
    def __init__(self,s):
        self.s=s
        self.i=0

    def __iter__(self):
        return self

    def __next__(self):
        if self.i < len(self.s):
            ch=self.s[self.i]
            self.i+=2
            return ch
        raise StopIteration

obj=EvenIndex("PYTHON")     #P
for x in obj:               #T
    print(x)                #O

#10. Implement a generator that yields running maximum from a list Example:
#[3,1,4,2] 3, 3, 4, 4
def maxrun(lst):
    m=lst[0]

    for i in lst:
        if i > m:
            m=i
        yield m
for x in maxrun([3,1,4,2]):
    print(x)
#3
#3
#4
#4