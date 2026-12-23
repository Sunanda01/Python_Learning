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

## K. Advanced Python Modules
### K.1. Python `collections` Module

The **`collections` module** provides specialized data structures for storing and managing data.

### 1. `Counter`
Counts how often each element appears.

```python
from collections import Counter

data = ['a', 'b', 'a', 'c', 'b', 'a']
print(Counter(data))
# Counter({'a': 3, 'b': 2, 'c': 1})
```

### 2. `defaultdict`
Supplies a default value when a key is missing.

```python
from collections import defaultdict

d = defaultdict(int)
d['a'] += 1
d['b'] += 2
print(d['c'])  # 0
```

Here, `int` supplies the default value `0`.

### 3. `deque`
Efficiently adds or removes items at either end.

```python
from collections import deque

d = deque([1, 2, 3])
d.appendleft(0)
d.append(4)
print(d)  # deque([0, 1, 2, 3, 4])
```

### 4. `namedtuple`
Lets you access tuple fields by name.

```python
from collections import namedtuple

Student = namedtuple('Student', ['name', 'age'])
s = Student('Sunanda', 25)
print(s.name)  # Sunanda
print(s.age)   # 25
```

### 5. `OrderedDict`
Provides order-related dictionary operations.

```python
from collections import OrderedDict

d = OrderedDict()
d['a'] = 1
d['b'] = 2
d.move_to_end('a')
print(d)  # OrderedDict([('b', 2), ('a', 1)])
```

**Note:** Regular dictionaries also preserve insertion order in Python 3.7+.

### 6. `ChainMap`
Groups dictionaries into one lookup view.

```python
from collections import ChainMap

d1 = {'a': 1}
d2 = {'b': 2}
result = ChainMap(d1, d2)
print(result['a'])  # 1
print(result['b'])  # 2
```

**Most commonly useful:** `Counter`, `defaultdict`, and `deque`.

---

### K.2. Python File and Folder Handling

Python provides modules to open, read, create, copy, move, and delete files and folders.

### 1. Opening and Reading Files

Python provides the built-in `open()` function.

### Reading a File

```python
with open("example.txt", "r") as file:
    print(file.read())
```

### Writing to a File

```python
with open("example.txt", "w") as file:
    file.write("Hello Python")
```

### Appending to a File

```python
with open("example.txt", "a") as file:
    file.write("\nWelcome")
```

### File Modes

| Mode | Purpose |
|---|---|
| `r` | Read |
| `w` | Write (overwrites existing content) |
| `a` | Append |
| `x` | Create a new file |
| `rb` | Read binary files |

**Note:** `with open()` automatically closes the file.

---

### 2. `os` Module

The `os` module helps interact with the operating system.

```python
import os
```

### Get Current Working Directory

```python
print(os.getcwd())
```

### Change Current Directory

```python
os.chdir("folder_path")
```

### Create a Folder

```python
os.mkdir("new_folder")
```

### Create Nested Folders

```python
os.makedirs("parent/child", exist_ok=True)
```

### Check Whether a Path Exists

```python
print(os.path.exists("example.txt"))
```

### Check Whether a Path Is a File or Folder

```python
print(os.path.isfile("example.txt"))
print(os.path.isdir("new_folder"))
```

### Join Paths

```python
path = os.path.join("folder", "file.txt")
print(path)
```

### Delete a File

```python
os.remove("example.txt")
```

### Delete an Empty Folder

```python
os.rmdir("empty_folder")
```

**Note:** `os.remove()` permanently deletes a file.

### Lists files and folders inside a specified directory.

```python
os.listdir(path)
```

**Example**

```python
import os

print(os.listdir("."))
```

**Example Output**

```python
['file1.txt', 'file2.txt', 'folder1']
```

### Key Points

- `"."` represents the current directory.
- Lists files and folders at only one level.
- Does not explore subfolders.
- Returns a list of names.

### Explore a directory and all its subfolders recursively.

```python
os.walk(path)
```

**Example**

```python
import os

for root, dirs, files in os.walk("."):
    print("Current Folder:", root)
    print("Subfolders:", dirs)
    print("Files:", files)
```

**Example Output**

```text
Current Folder: .
Subfolders: ['folder1']
Files: ['file1.txt', 'file2.txt']

Current Folder: ./folder1
Subfolders: []
Files: ['file3.txt']
```

### Understanding the Variables

| Variable | Meaning |
|---|---|
| `root` | Current folder path |
| `dirs` | List of subfolders |
| `files` | List of files in the current folder |

### Key Points

- Recursively explores folders and subfolders.
- Returns an iterator containing `(root, dirs, files)` tuples.
- Useful for searching files across multiple folders.

### Difference Between `os.listdir()` and `os.walk()`

| `os.listdir()` | `os.walk()` |
|---|---|
| Lists immediate contents | Explores all subfolders |
| Non-recursive | Recursive |
| Returns a list | Returns an iterator of tuples |
| Useful for checking one folder | Useful for exploring entire directory structures |

**Remember:**

- `os.listdir()` → One folder level.
- `os.walk()` → All folder levels.

---

### 3. `shutil` Module

The `shutil` module is used for copying, moving, and deleting files and folders.

```python
import shutil
```

### Copy a File

```python
shutil.copy("source.txt", "destination.txt")
```

### Copy a File With Metadata

```python
shutil.copy2("source.txt", "destination.txt")
```

### Copy an Entire Folder

```python
shutil.copytree("source_folder", "backup_folder")
```

### Move a File or Folder

```python
shutil.move("source.txt", "new_folder/")
```

### Delete an Entire Folder

```python
shutil.rmtree("old_folder")
```

**Important:** `shutil.rmtree()` permanently deletes a folder and everything inside it.

---

### 4. `send2trash` Module

The `send2trash` module safely deletes files and folders by moving them to the system Recycle Bin or Trash.

### Installation

```bash
pip install send2trash
```

### Example

```python
import send2trash
send2trash.send2trash("example.txt")
```

### Delete a Folder Safely

```python
send2trash.send2trash("old_folder")
```

### Key Points

- Moves files and folders to Trash.
- Allows recovery when supported by the system.
- Safer than permanent deletion.

---

### 5. Difference Between `os`, `shutil`, and `send2trash`

| Operation | Module | Function |
|---|---|---|
| Get current directory | `os` | `os.getcwd()` |
| Change directory | `os` | `os.chdir()` |
| List files | `os` | `os.listdir()` |
| Explore subfolders | `os` | `os.walk()` |
| Create folder | `os` | `os.mkdir()` |
| Create nested folders | `os` | `os.makedirs()` |
| Check path existence | `os` | `os.path.exists()` |
| Delete empty folder | `os` | `os.rmdir()` |
| Delete file permanently | `os` | `os.remove()` |
| Copy file | `shutil` | `shutil.copy()` |
| Copy file with metadata | `shutil` | `shutil.copy2()` |
| Copy folder | `shutil` | `shutil.copytree()` |
| Move file/folder | `shutil` | `shutil.move()` |
| Delete folder permanently | `shutil` | `shutil.rmtree()` |
| Move file/folder to Trash | `send2trash` | `send2trash.send2trash()` |

---

### 6. Quick Revision

| Function / Module | Remember As |
|---|---|
| `open()` | Read and write files |
| `os.getcwd()` | Get current directory |
| `os.chdir()` | Change directory |
| `os.listdir()` | List one folder level |
| `os.walk()` | Explore all folder levels |
| `os.mkdir()` | Create folder |
| `os.path.exists()` | Check path existence |
| `shutil.copy()` | Copy file |
| `shutil.copytree()` | Copy entire folder |
| `shutil.move()` | Move file or folder |
| `shutil.rmtree()` | Permanently delete folder |
| `send2trash.send2trash()` | Move to Trash |

---

### K.3. Python `datetime` Module

The `datetime` module is used to work with dates, times, and time differences.

### 1. Important Classes

| Class | Purpose |
|---|---|
| `date` | Stores year, month, and day |
| `time` | Stores hours, minutes, and seconds |
| `datetime` | Stores both date and time |
| `timedelta` | Calculates time differences |
| `timezone` | Represents a fixed UTC offset |

### 2. Date and Time

```python
from datetime import date, time, datetime

# Current date
print(date.today())

# Current date and time
print(datetime.now())

# Create a date
d = date(2026, 12, 21)
print(d)  # 2026-12-21

# Create a time
t = time(10, 30, 45)
print(t)  # 10:30:45
```

### 3. `timedelta()`

Used to add, subtract, or calculate differences between dates.

```python
from datetime import datetime, timedelta

today = datetime(2026, 12, 21)

future = today + timedelta(days=5)
print(future)  # 2026-12-26 00:00:00
```

### 4. `strftime()`

Converts a date/time object into a formatted string.

```python
from datetime import datetime

dt = datetime(2026, 12, 21)

print(dt.strftime("%d-%m-%Y"))
# 21-12-2026
```

### 5. `strptime()`

Converts a string into a datetime object.

```python
from datetime import datetime

dt = datetime.strptime("21-12-2026", "%d-%m-%Y")

print(dt)
# 2026-12-21 00:00:00
```

### 6. Common Date Format Codes

| Code | Meaning |
|---|---|
| `%Y` | Four-digit year |
| `%m` | Month |
| `%d` | Day |
| `%H` | Hour (24-hour format) |
| `%M` | Minutes |
| `%S` | Seconds |
| `%A` | Weekday name |
| `%B` | Month name |

---

### K.4. Python Debugger (`pdb`)

Python provides a built-in `pdb` module to debug code, identify errors, and inspect variables step by step.

### 1. Using `pdb`

```python
import pdb

x = 10
y = 20

pdb.set_trace()  # Execution pauses here

result = x + y
print(result)
```

`pdb.set_trace()` pauses execution and allows debugging commands.

### 2. Important Debugger Commands

| Command | Purpose |
|---|---|
| `n` | Execute next line |
| `s` | Step into a function |
| `c` | Continue execution |
| `q` | Quit debugging |
| `p variable` | Print variable value |
| `l` | Show surrounding code |
| `w` | Show call stack |
| `r` | Run until current function returns |
| `b 10` | Set breakpoint at line 10 |

## 3. Using `breakpoint()`

Python 3.7+ provides a built-in `breakpoint()` function.

```python
x = 5
y = 10

breakpoint()

print(x + y)
```

By default, `breakpoint()` starts the `pdb` debugger.

### 4. Debugging from Terminal

```bash
python -m pdb example.py
```

Runs the Python file using the debugger.

---

### K.5. Timing (`time` and `timeit`)

Python provides `time` and `timeit` modules to measure code execution time.

### 1. `time` Module

Used to measure execution time and add delays.

```python
import time

start = time.perf_counter()

for i in range(1000000):
    pass

end = time.perf_counter()

print("Execution Time:", end - start)
```

### 2. `timeit` Module

Used to measure the performance of small code snippets.

```python
import timeit

t = timeit.timeit(
    "sum(range(100))",
    number=10000
)

print(t)
```

### 3. Important Functions

| Function | Purpose |
|---|---|
| `time.time()` | Returns current timestamp |
| `time.sleep(2)` | Pauses execution for 2 seconds |
| `time.perf_counter()` | Measures elapsed time accurately |
| `timeit.timeit()` | Measures repeated code execution |
| `timeit.repeat()` | Repeats timing tests |

**Remember:**
- `time` → General timing and delays.
- `timeit` → Performance testing.
- `perf_counter()` → Preferred for measuring elapsed time.

---

### K.6. Zipping and unzipping in Python is done with the built-in zipfile module.
### 1. Zipping (create a zip)
```python
import zipfile
with zipfile.ZipFile('output.zip', 'w') as z:
    z.write('file1.txt')
    z.write('file2.jpg')
```
`'w'` = write mode. Add as many `z.write()` as we want.

*To zip a whole folder:*

```python
import shutil
shutil.make_archive('output', 'zip', 'my_folder')
```

### 2. Unzipping (extract a zip)
```python
import zipfile
with zipfile.ZipFile('output.zip', 'r') as z:
    z.extractall('extracted_folder')
```

`'r'` = read mode. extractall() extracts everything to that folder.
### 3. See files inside without extracting
```python
with zipfile.ZipFile('output.zip', 'r') as z:
    print(z.namelist())
```
---

## L.Working with Images `pillow`
```python
# Syntax
pip install pillow
```

```python
from PIL import Image

# 1. Open Image
mac=Image.open('example.jpg')

# 2. Get Type
type(mac)

# 3. Display image
mac 
mac.show

# 4. Size
mac.size          #(width, height)

# 5. filename
mac.filename

# 6. Get format description
mac.format_description

# 7. To crop img
mac.crop(0,0,100,100)          # (left, upper, right, lower)

# 8. Resize image
mac.resize((val1,val2))

# 9. Rotate img
mac.rotate(90)

# 10. Color Transparency
#  RGBA code
image.putalpha(val)
image1.paste(im=image2,box=(0,0),mask=image2)

# 11. Save image
image.save("image2.png")
```

---

## M. Emails with Python


---

## N. Working with PDFs and Spreadsheet CSV File


---

## O. Web Scraping with Python


---

## P. Introduction to GUIs


---
