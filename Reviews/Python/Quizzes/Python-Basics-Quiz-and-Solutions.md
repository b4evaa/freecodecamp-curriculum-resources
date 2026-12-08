
# Python Basics Quiz — Solutions & Explanations

A detailed answer guide covering all 20 questions from the Python Basics Quiz.

---

## Question 1: Checking Data Types

**Question:** Which of the following functions is used to check if a variable matches a specific data type?

- isdata()
- istype()
- isinstance()
- isvariable()

**Correct Answer: `isinstance()`**

### Explanation

The `isinstance()` function checks whether an object belongs to a specified data type or class.

It returns a Boolean value:
- `True` if the object matches the specified type.
- `False` if it does not.

**Example:**

```python
greeting = 'Hello world'
name = 'John Doe'

print(isinstance(greeting, str))  # True
print(isinstance(name, int))      # False
```

In this example:
- `greeting` contains a string, so it matches `str`.
- `name` also contains a string, not an integer, so checking it against `int` returns `False`.

You can also check against multiple types by passing a tuple:

```python
account_balance = 12

print(isinstance(account_balance, (int, float)))  # True
```

**Key takeaway:** `isinstance()` checks whether a value belongs to a particular data type.

---

## Question 2: String Concatenation

**Question:** Which of the following is NOT a form of string concatenation?

**Correct Answer: Option 3 — with an important syntax correction.**

### Explanation

String concatenation means combining strings to create a single string.

Python supports several ways of doing this.

**Option 1: Using the `+=` operator**

```python
greeting = 'My name is '
developer = 'Jessica'

greeting += developer

print(greeting)
# My name is Jessica
```

The `+=` operator combines the existing string with another string and assigns the result back to the variable.

**Option 2: Using the `+` operator**

```python
developer = 'Jessica'
age = 30

greeting = 'My name is ' + developer + ' and I am ' + str(age) + ' years old.'
```

The `+` operator combines strings.

Notice that `age` is converted into a string using `str(age)` before being concatenated. Python cannot directly concatenate a string and an integer.

**Option 3: Using an f-string**

The original quiz contains:

```python
greeting = x'My name is {developer}.'
```

There is a typo here. The intended syntax is:

```python
developer = 'Jessica'

greeting = f'My name is {developer}.'

print(greeting)
# My name is Jessica.
```

An f-string uses an `f` before the quotation marks. Expressions inside curly brackets `{}` are evaluated and inserted into the string.

F-strings are a form of string formatting and interpolation. They can also combine text and variable values, although they are not conventional concatenation using `+` or `+=`.

**Option 4: Using the `+` operator**

```python
developer = 'Jessica'

greeting = 'My name is ' + developer + '.'
```

This is also string concatenation.

**Key takeaway:** The intended answer is Option 3 because it uses an f-string rather than conventional concatenation. The `x` in the original code should be `f`.

---

## Question 3: Finding the Length of a String

**Question:** Which function returns the number of characters in a string?

**Correct Answer: `len()`**

### Explanation

The built-in `len()` function returns the number of items in an object.

When used with a string, it counts the number of characters.

**Example:**

```python
developer = 'Jessica'

print(len(developer))
# 7
```

The word Jessica contains seven characters.

Spaces and punctuation are also counted as characters.

**Another example:**

```python
message = 'Hello world!'

print(len(message))
# 12
```

The space between `Hello` and `world!` is included in the count.

**Key takeaway:** `len()` returns the length of a string, including spaces and punctuation.

---

## Question 4: The `endswith()` Method

**Question:** What will the result be in this example?

```python
developer = 'Naomi'

result = developer.endswith('N')
```

**Correct Answer: `False`**

### Explanation

The `endswith()` string method checks whether a string ends with a specified suffix.

It returns a Boolean value:
- `True` if the string ends with the specified characters.
- `False` if it does not.

In this example:

```python
developer = 'Naomi'

result = developer.endswith('N')

print(result)
# False
```

The string `'Naomi'` starts with the letter `N`, but it ends with the letter `i`.

Therefore, the condition is false.

**Comparison:**

```python
developer = 'Naomi'

print(developer.startswith('N'))  # True
print(developer.endswith('i'))    # True
```

**Key takeaway:**
- `startswith()` checks the beginning of a string.
- `endswith()` checks the end of a string.

---

## Question 5: Adding a Float and an Integer

**Question:** What happens when you add a float and an integer?

**Correct Answer: The result will be a float.**

### Explanation

Python supports arithmetic operations between integers and floating-point numbers.

An integer (`int`) is a whole number without a decimal component.

A float (`float`) is a number that contains a decimal component.

When you add an integer and a float, Python automatically converts the integer to a float for the calculation.

This is an example of type promotion.

**Example:**

```python
int_1 = 56
float_1 = 5.4

print(int_1 + float_1)
# 61.4
```

The result is `61.4`, which is a float.

You can verify this using `type()`:

```python
result = int_1 + float_1

print(type(result))
# <class 'float'>
```

**Key takeaway:** When an integer and a float are added, the result is a float.

---

## Question 6: Defining a Function

**Question:** Which of the following is the correct way to define a function?

**Correct Answer: Option 3**

```python
def get_sum(num_1, num_2):
    return num_1 + num_2
```

### Explanation

In Python, functions are defined using the `def` keyword.

The general syntax is:

```python
def function_name(parameters):
    # Function body
    return result
```

Let's break down the correct answer.

```python
def get_sum(num_1, num_2):
    return num_1 + num_2
```

- `def` tells Python that a function is being defined.
- `get_sum` is the function name.
- `num_1` and `num_2` are parameters.
- The colon `:` marks the beginning of the function body.
- `return` sends the calculated result back to the caller.

**Calling the function:**

```python
result = get_sum(5, 10)

print(result)
# 15
```

Here, `5` and `10` are arguments passed into the function.

**Why the other options are incorrect:**

- Option 1 uses square brackets instead of parentheses.
- Option 2 is missing the colon after the function definition.
- Option 4 uses `set` instead of the required `def` keyword.

**Key takeaway:** Functions are defined using `def`, followed by the function name, parentheses, parameters, and a colon.

---

## Question 7: The `pass` Statement and `None`

**Question:** What will be printed to the terminal?

```python
def greet():
    pass

print(greet())
```

**Correct Answer: `None`**

### Explanation

The `pass` statement is a placeholder.

It allows you to define a function, loop, conditional statement, or other code block without adding an implementation yet.

It does not return a value.

In Python, if a function does not explicitly return a value, it implicitly returns `None`.

**Example:**

```python
def greet():
    pass

result = greet()

print(result)
# None
```

The function executes, but because it has no return statement, Python returns `None` automatically.

**Compare this with an explicit return:**

```python
def greet():
    return 'Hello!'

print(greet())
# Hello!
```

**Key takeaway:** `pass` does nothing, and a function without an explicit return value implicitly returns `None`.

---

## Question 8: Variable Naming Conventions

**Question:** Which of the following statements is false when naming variables?

**Correct Answer: Variable names must be no longer than 10 characters; otherwise, Python will raise an error.**

### Explanation

Python does not impose a 10-character limit on variable names.

Variable names can be much longer than 10 characters.

However, Python does have naming rules.

**Valid variable names:**

```python
name = 'Jessica'
user_age = 25
total_number_of_students = 30
_private_variable = 100
```

**Invalid variable names:**

```python
2name = 'Jessica'  # Cannot start with a number
user-age = 25      # Hyphens are not allowed
class = 'Python'   # Reserved keyword
```

### Python variable naming rules

1. Variable names must start with a letter or an underscore.
2. They can contain letters, numbers, and underscores.
3. They cannot start with a number.
4. They cannot be Python reserved keywords.
5. Variable names are case-sensitive.

For example:

```python
age = 20
Age = 25
AGE = 30
```

These are three different variables.

**Key takeaway:** Python does not have a 10-character variable-name limit. Variable names must follow Python's naming rules, but they can be long.

---

## Question 9: Built-in Data Types

**Question:** Which of the following is NOT a built-in data type in Python?

- int
- Generic
- float
- NoneType

**Correct Answer: `Generic`**

### Explanation

Python has several built-in data types.

Some common examples include:

| Data type | Description | Example |
|---|---|---|
| `int` | Integer | `10` |
| `float` | Floating-point number | `4.5` |
| `str` | String | `'Hello'` |
| `bool` | Boolean | `True` |
| `list` | List | `[1, 2, 3]` |
| `tuple` | Tuple | `(1, 2, 3)` |
| `dict` | Dictionary | `{'name': 'Jessica'}` |
| `set` | Set | `{1, 2, 3}` |
| `NoneType` | Type of `None` | `None` |

`Generic` is not a standard built-in Python data type.

`NoneType`, however, is a real built-in type.

**Example:**

```python
result = None

print(type(result))
# <class 'NoneType'>
```

**Key takeaway:** `None` is a value, and `NoneType` is the data type of that value.

---

## Question 10: Converting a String to Uppercase

**Question:** Which method returns a new string with all characters converted to uppercase?

**Correct Answer: Option 3 — `developer.upper()`**

### Explanation

The `upper()` method converts all cased characters in a string to uppercase.

**Example:**

```python
developer = 'Jessica'

print(developer.upper())
# JESSICA
```

The method returns a new string. It does not directly modify the original string because strings are immutable in Python.

**Compare the methods:**

```python
developer = 'Jessica'

print(developer.upper())    # JESSICA
print(developer.lower())    # jessica
print(developer.isupper())  # False
```

- `upper()` converts characters to uppercase.
- `lower()` converts characters to lowercase.
- `isupper()` checks whether the cased characters are uppercase and returns a Boolean.

**Key takeaway:** `upper()` transforms a string; `isupper()` checks a string.

---

## Question 11: Getting Input from a User

**Question:** Which function is used to get input from a user?

**Correct Answer: `input()`**

### Explanation

The built-in `input()` function allows a program to receive information entered by a user.

It pauses the program and waits for the user to enter something.

**Example:**

```python
name = input('What is your name? ')

print(name)
```

If the user enters:

```text
Jessica
```

The program stores the value in the variable `name`.

An important detail: `input()` returns a string, even when the user enters a number.

**Example:**

```python
age = input('Enter your age: ')

print(type(age))
# <class 'str'>
```

If you need a number for mathematical calculations, you must convert the input.

```python
age = int(input('Enter your age: '))

print(type(age))
# <class 'int'>
```

**Key takeaway:** `input()` receives user input and returns it as a string by default.

---

## Question 12: String Slicing

**Question:** What will be the result of the following code?

```python
message = 'Python is fun!'

print(message[0:6])
```

**Correct Answer: `'Python'`**

### Explanation

String slicing allows you to extract a portion of a string.

The general syntax is:

```python
string[start:stop:step]
```

- `start` specifies where extraction begins.
- `stop` specifies where extraction ends.
- `step` specifies the interval between selected characters.

An important rule: the stop index is exclusive. This means the character at the stop position is not included.

Let's examine the string:

```text
P  y  t  h  o  n     i  s
0  1  2  3  4  5  6  7  8
```

When we write:

```python
message[0:6]
```

Python starts at index `0` and extracts characters up to, but not including, index `6`.

Therefore:

```text
Python
```

**Additional examples:**

```python
message = 'Python is fun!'

print(message[0:6])   # Python
print(message[:6])    # Python
print(message[7:])    # is fun!
print(message[::-1])  # !nuf si nohtyP
```

**Key takeaway:** The start index is included, but the stop index is excluded.

---

## Question 13: The `split()` Method

**Question:** What does the `split()` method do?

**Correct Answer: It splits a string into a list of substrings.**

### Explanation

The `split()` method separates a string into smaller parts and returns those parts as a list.

You can specify a separator to determine where the string should be split.

**Example:**

```python
dashed_name = 'example-dashed-name'

split_words = dashed_name.split('-')

print(split_words)
# ['example', 'dashed', 'name']
```

The hyphen `-` is the separator.

Python splits the string wherever it encounters that separator.

You can also use `split()` without specifying a separator.

```python
sentence = 'Python is fun'

words = sentence.split()

print(words)
# ['Python', 'is', 'fun']
```

When no separator is specified, Python splits on whitespace.

**Key takeaway:** `split()` converts a string into a list of substrings.

---

## Question 14: The `join()` Method

**Question:** What will the following code print to the terminal?

```python
example_list = ['example', 'dashed', 'name']

joined_str = ' '.join(example_list)

print(joined_str)
```

**Correct Answer: `example dashed name`**

### Explanation

The `join()` method combines a collection of strings into one string.

The string on which you call `join()` becomes the separator between the elements.

Let's examine the code:

```python
example_list = ['example', 'dashed', 'name']

joined_str = ' '.join(example_list)
```

The separator is a space:

```python
' '
```

Python takes each element in the list and joins them together, inserting a space between each one.

The result is:

```text
example dashed name
```

**Different separators produce different results:**

```python
example_list = ['example', 'dashed', 'name']

print(' '.join(example_list))
# example dashed name

print('-'.join(example_list))
# example-dashed-name

print(''.join(example_list))
# exampledashedname
```

**Key takeaway:** `join()` combines strings, and the string before `.join()` determines the separator.

---

## Question 15: The `str.maketrans()` Method

**Question:** Which method creates a table of one-to-one character mappings for translation?

**Correct Answer: `str.maketrans()`**

### Explanation

The `str.maketrans()` method creates a translation table.

This table can be used with the `translate()` string method to replace characters in a string.

**Example:**

```python
translation_table = str.maketrans('ae', '12')

message = 'apple'

translated_message = message.translate(translation_table)

print(translated_message)
# 1ppl2
```

Let's break this down:

```python
str.maketrans('ae', '12')
```

This creates a mapping:
- `a` becomes `1`.
- `e` becomes `2`.

Then:

```python
message.translate(translation_table)
```

Applies those replacements to the string.

**Key takeaway:**
- `str.maketrans()` creates the translation table.
- `translate()` applies the translation table to a string.

---

## Question 16: The Exponentiation Operator

**Question:** What will be the result of the following code?

```python
int_1 = 4
int_2 = 2

print(int_1 ** int_2)
```

**Correct Answer: `16`**

### Explanation

The `**` operator performs exponentiation.

Exponentiation means raising one number to the power of another.

In this example:

```python
4 ** 2
```

This means:

```text
4 × 4 = 16
```

Therefore:

```python
print(4 ** 2)
# 16
```

**Additional examples:**

```python
print(2 ** 3)  # 8
print(3 ** 2)  # 9
print(5 ** 2)  # 25
```

**Key takeaway:** `**` is the exponentiation operator. It raises a number to the power of another number.

---

## Question 17: The `find()` Method

**Question:** What does the `find()` method return if no substring occurrences are found in a string?

**Correct Answer: `-1`**

### Explanation

The `find()` string method searches for a substring and returns the index of its first occurrence.

If the substring does not exist, it returns `-1`.

**Example:**

```python
developer = 'Naomi'

print(developer.find('N'))
# 0
```

The letter `N` appears at index `0`.

Now consider:

```python
city = 'Los Angeles'

print(city.find('New'))
# -1
```

The substring `'New'` does not exist in `'Los Angeles'`.

Therefore, Python returns `-1`.

**Key takeaway:** `find()` returns the position of a substring when found, or `-1` when it is not found.

---

## Question 18: The `count()` Method

**Question:** Which method counts how many times a substring appears in a string?

**Correct Answer: `count()`**

### Explanation

The `count()` string method counts how many times a specified substring occurs in a string.

**Example:**

```python
city = 'Los Angeles'

print(city.count('e'))
# 2
```

The letter `e` appears twice in the string.

Another example:

```python
message = 'hello hello'

print(message.count('hello'))
# 2
```

The substring `'hello'` appears twice.

An important detail: `count()` counts non-overlapping occurrences.

For example:

```python
print('aaaa'.count('aa'))
# 2
```

Python finds two non-overlapping occurrences of `'aa'`.

**Key takeaway:** `count()` returns the number of non-overlapping occurrences of a specified substring.

---

## Question 19: Floor Division

**Question:** What does floor division do in Python?

**Correct Answer: It divides two numbers and rounds down the result to the nearest whole number.**

### Explanation

Floor division uses the `//` operator.

It performs division and rounds the result down to the nearest integer value.

**Example:**

```python
int_1 = 56
int_2 = 12

print(int_1 // int_2)
# 4
```

Regular division would produce:

```python
print(56 / 12)
# 4.666666666666667
```

Floor division rounds down:

```python
print(56 // 12)
# 4
```

**Compare the operators:**

| Operator | Purpose | Example |
|---|---|---|
| `/` | Division | `10 / 3` gives `3.333...` |
| `//` | Floor division | `10 // 3` gives `3` |
| `%` | Modulo (remainder) | `10 % 3` gives `1` |
| `**` | Exponentiation | `4 ** 2` gives `16` |

One important distinction: floor division rounds toward negative infinity, not simply toward zero.

For example:

```python
print(-7 // 2)
# -4
```

**Key takeaway:** `//` performs floor division, rounding the quotient down.

---

## Question 20: The `round()` Function

**Question:** Which function rounds a number to the nearest whole integer?

**Correct Answer: `round()`**

### Explanation

The built-in `round()` function rounds a number to a specified precision.

When you provide only one argument, it rounds to the nearest whole number.

**Example:**

```python
num_1 = 3.4
num_2 = 7.7

print(round(num_1))
# 3

print(round(num_2))
# 8
```

You can also specify the number of decimal places using a second argument.

**Example:**

```python
num = 3.14159

print(round(num, 2))
# 3.14
```

Here, the second argument `2` tells Python to round to two decimal places.

**Important note:** Python uses a rounding rule called ties-to-even for exact halfway cases. For example:

```python
print(round(2.5))  # 2
print(round(3.5))  # 4
```

**Key takeaway:** `round()` rounds numbers to the requested precision. With one argument, it rounds to a whole number.

---

# Final Answer Summary

| Question | Correct Answer |
|---|---|
| 1 | `isinstance()` |
| 2 | Option 3 — intended f-string |
| 3 | `len()` |
| 4 | `False` |
| 5 | Float |
| 6 | Option 3 — `def get_sum(...)` |
| 7 | `None` |
| 8 | No 10-character variable-name limit |
| 9 | `Generic` |
| 10 | `developer.upper()` |
| 11 | `input()` |
| 12 | `Python` |
| 13 | Splits a string into a list |
| 14 | `example dashed name` |
| 15 | `str.maketrans()` |
| 16 | `16` |
| 17 | `-1` |
| 18 | `count()` |
| 19 | Floor division (`//`) |
| 20 | `round()` |

---

# Important Concepts to Remember

1. `isinstance()` checks whether an object belongs to a specified data type.
2. `len()` returns the number of characters in a string.
3. `startswith()` and `endswith()` check the beginning and end of a string.
4. `def` defines a function.
5. `pass` is a placeholder statement.
6. A function without an explicit return value implicitly returns `None`.
7. Python variable names have no fixed 10-character limit.
8. `input()` returns a string by default.
9. String slicing uses an inclusive start index and an exclusive stop index.
10. `split()` separates a string into a list.
11. `join()` combines strings using a separator.
12. `str.maketrans()` creates a translation table, while `translate()` applies it.
13. `**` performs exponentiation.
14. `//` performs floor division.
15. `find()` returns `-1` when a substring cannot be found.
16. `count()` counts non-overlapping substring occurrences.
17. `round()` rounds numbers to a specified precision.

---

**Source:** Python Basics Review — freeCodeCamp curriculum review material.

**Assessment:** Python Basics Quiz — 20 questions.

**Note:** These are independent study explanations and quiz answers, not official freeCodeCamp certification results.
