# Python Notes

## Why Python?

- Designed for clear, logical code i.e. easy to read and learn
- Lots of existing libraries & frameworks that allows users to apply Python to a wide variety of tasks

## What can be done with Python?

### 1. Automate Simple Tasks
- Searching for files and editing them
- Scraping info from a website
- Reading and editing excel file
- Work with PDFs
- Automate emails and text messages
- Fill out forms

### 2. DS and ML
- Analyze large data files
- Create visualization
- Perform ML tasks
- Create and run predictive algo

### 3. Create Websites
- Frameworks such as Django and Flask to handle BE of a website and user data
- Create interactive dashboards for users

---

## A. For Loops Syntax

### 1. For List / Array
Works for array or strings

```python
my_list = [10, 20, 30]

for i in my_list:
    print(i)
```

### 2. For Tuple
For list of tuples - unpack `a, b`

```python
my_tuple_list = [(1, 2), (3, 4), (5, 6)]

for (a, b) in my_tuple_list:
    print(a, "\t", b)
```

### 3. For Dict - Keys Only

```python
my_dict = {'a': 10, 'b': 20}

for item in my_dict:
    print(item)
```

### 4. For Dict - Items

```python
my_dict = {'a': 10, 'b': 20}

for i in my_dict.items():
    print(i)
# Output: ('a', 10)
#         ('b', 20)
```

### 5. For Dict - Key, Value Unpacked

```python
my_dict = {'a': 10, 'b': 20}

for key, value in my_dict.items():
    print(value)
# Output: 10
#         20
```

### 6. For Dict - Values Only

```python
my_dict = {'a': 10, 'b': 20}

for value in my_dict.values():
    print(value)
# Output: 10
#         20
```
---

## B. Zip in Python - Combine Multiple Lists

**Theory:**
- `zip()` combines 2 or more lists / iterables together
- It pairs 1st item with 1st item, 2nd with 2nd, and so on
- It returns tuples: `(item1, item2, item3)`
- It stops at the shortest list - if one list is smaller, extra items in longer lists are ignored
- Useful when you want to loop over multiple lists at the same time

```python
mylist1 = [1, 2, 3, 4, 5, 6]
mylist2 = ['a', 'b', 'c']
mylist3 = [100, 200, 300]

for item in zip(mylist1, mylist2, mylist3):
    print(item)

# Output:
# (1, 'a', 100)
# (2, 'b', 200)
# (3, 'c', 300)
# Stops here because mylist2 and mylist3 have only 3 items
```

Unpacking with zip: 
```python
for x, y, z in zip(mylist1, mylist2, mylist3):
    print(x, y, z)
```

### List Comprehension

**Theory:**
- A short way to create a new list from an old list in one line
- Instead of writing `for` loop + `append()`, you write it in `[]`
- Syntax: `[expression for item in list if condition]`
- Faster to write and easy to read

**Normal Way vs List Comprehension:**

```python
# Normal way
numbers = [1, 2, 3, 4, 5]
squares = []
for n in numbers:
    squares.append(n * n)
print(squares)  # [1, 4, 9, 16, 25]

# List Comprehension way - same result in 1 line
squares = [n * n for n in numbers]
print(squares)  # [1, 4, 9, 16, 25]
```
---

## C. Function with Parameter + .format()
- `def` is used to create a function
- `name` inside `()` is a parameter - a variable that gets value when you call the function
- `.format(name)` puts the value of `name` inside `{}` in the string
- This is old style string formatting in Python

```python
def myfunc(name):
    print('Hello {}'.format(name))

myfunc('Sunanda')
# Output: Hello Sunanda

```
---

## D. Map, Filter & Lambda - Basic Overview

### 1. Lambda - Small Anonymous Function

**Theory:**
- A function without a name, written in 1 line
- Used when you need a small function only once
- Syntax: `lambda arguments: expression`

```python
# Normal function
def square(x):
    return x**2

# Same with lambda
square = lambda x: x**2
print(square(5))  # 25

add = lambda a, b: a + b
print(add(2, 3))  # 5
```

### 2. Map - Change Every Item

**Theory:**
- Applies a function to **every** item in a list
- Returns same number of items, but changed
- Syntax: `map(function, list)`

```python
nums = [1, 2, 3, 4]

# Without map
# [1, 4, 9, 16]

# With map + lambda
result = list(map(lambda x: x**2, nums))
print(result)  # [1, 4, 9, 16]

names = ['sunanda', 'sadhu']
result = list(map(lambda n: n.upper(), names))
print(result)  # ['SUNANDA', 'SADHU']
```

### 3. Filter - Keep Only Some Items
**Theory:**
- Keeps only items where condition is True
- Returns fewer items
- Syntax: `filter(function, list)`

```python
nums = [1, 2, 3, 4, 5, 6]

result = list(filter(lambda x: x % 2 == 0, nums))
print(result)  # [2, 4, 6]

words = ['hi', 'hello', 'anthropomorphism']
result = list(filter(lambda w: len(w) > 3, words))
print(result)  # ['hello', 'anthropomorphism']

```

### 4. Map + Filter + Lambda Together

```python
nums = [1, 2, 3, 4, 5, 6]

# Filter even numbers, then square them
result = list(map(lambda x: x**2, filter(lambda x: x % 2 == 0, nums)))
print(result)  # [4, 16, 36]
```
---

## E. LEGB Rule:

- **L: Local** — Names assigned in any way within a function (`def` or `lambda`), and not declared `global` in that function.
- **E: Enclosing function locals** — Names in the local scope of any and all enclosing functions (`def` or `lambda`), from inner to outer.
- **G: Global (module)** — Names assigned at the top-level of a module file, or declared `global` in a `def` within the file.
- **B: Built-in (Python)** — Names preassigned in the built-in names module: `open`, `range`, `SyntaxError`, ...

Example
```python
x = "Global"  # G

def outer():
    x = "Enclosing"  # E

    def inner():
        x = "Local"  # L
        print(x)

    inner()
    print(x)

outer()
print(x)
print(len("hi"))  # B - Built-in

# Output:
# Local
# Enclosing
# Global
# 2
```
---
## F. *args & **kwargs
### 1. *args - Many Positional Values
Collects extra values as a TUPLE.
```python
def myfunc(*args):
    sum=0
    for i in args:
        sum+=i
    return sum
```

### 2. **kwargs - Many Named Values
Collects extra named values as a DICT.
```python
def info(**kwargs):
    print(kwargs)  # {'name': 'Sunanda', 'age': 20}

info(name='Sunanda', age=20)
```

### 3. Together
```python
def func(a, *args, **kwargs):
    print(a)
    print(args)
    print(kwargs)

func(10, 20, 30, name='Sunanda')
# a = 10
# args = (20, 30)
# kwargs = {'name': 'Sunanda'}
```
---

## G. Lambda 

Lambda = Small, one-line, nameless function.

```python
## Normal Function
def add(a, b):
    return a + b

# Using Lambda
add = lambda a, b: a + b
print(add(2, 3))  # 5
```

`Syntax`: 
*`lambda arguments: expression`*
### No def, No return, No name needed

### Common Use
```python
# Sort by last value
data.sort(key=lambda x: x[1])

# Filter
list(filter(lambda x: x > 10, [5, 15, 20]))

# With map
list(map(lambda x: x * 2, [1, 2, 3]))  # [2, 4, 6]
```
---

## H. __name__ and "__main__" in Python

### What is __name__?
Every Python file has a hidden variable `__name__`.

- If we RUN the file directly -> `__name__ == "__main__"`
- If we IMPORT the file in another file -> `__name__ == "file_name"`

### Example

**File: mycode.py**
```python
print(__name__)

def hello():
    print("Hi")

if __name__ == "__main__":
    hello()
```
`Case 1` : *`Run directly`*
```bash
python mycode.py
# Output: __main__
# Output: Hi
```
`Case 2` : *`Import in other file`*
```bash
import mycode
# Output: mycode
# hello() will NOT run
```

### Why Use It?
- To stop code from running automatically on import.
- Only run test / main code when file is run directly.

---

## I. Decorators
`Decorator` = Function that adds extra behaviour to another function,
without changing its code.

``` python
## Syntax
@decorator_name
def my_func():
    ...
```

**Example**
```python
def my_decorator(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper

@my_decorator
def hello():
    print("Hi")

hello()
# Output:
# Before
# Hi
# After
```

`Rule`
- Decorator takes a function, returns a new function
- Used for: Login check, Timing, Logging
---

## J. Generators 
- Generator = Function that gives values ONE BY ONE, not all at once.
- Saves memory.

### Normal Function vs Generator
**Normal - Returns all at once**
```python
def get_nums():
    return [1, 2, 3]  # All in memory
```

**Generator - Yields one by one**
```python
def get_nums():
    yield 1
    yield 2
    yield 3

for n in get_nums():
    print(n)
```

**Key Word: yield**
- `return` = Stop + Give value
- `yield` = Pause + Give value, resume later

**Example**
```python

def count_up(n):
    i = 1
    while i <= n:
        yield i
        i += 1

for x in count_up(3):
    print(x)  # 1, 2, 3
```

`Rule`
- Function with yield = Generator
- Call it -> Returns generator object, doesn't run yet
- Loop it -> Runs till next yield

---
