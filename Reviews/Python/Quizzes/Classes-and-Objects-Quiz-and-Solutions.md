# Classes and Objects — Quiz and Solutions

Solutions to the supplied 10-question quiz on Python class definitions, attributes, methods, and object instances.

> **Study note:** These are independent study notes prepared from the supplied quiz and topic review. They are not an official freeCodeCamp answer key.

## Questions and explanations

### 1. What is the correct way to define a class?

**Correct answer:** `class ClassName:` followed by an indented class body, such as `pass`.

A class definition starts with the class keyword, the class name, and a colon.

### 2. What is the purpose of the special `__init__()` method?

**Correct answer:** To initialize an object's attributes when an instance is created.

Python calls __init__() during instantiation. It commonly assigns initial values to instance attributes.

### 3. What is the difference between an instance attribute and a class attribute?

**Correct answer:** Instance attributes belong to a specific object; class attributes belong to the class and are shared by instances.

Instance attributes are commonly assigned through self in __init__(). Class attributes are defined directly in the class body.

### 4. How do you call a method named menu on an object named spam?

**Correct answer:** `spam.menu()`.

Call an instance method using the object, a dot, the method name, and parentheses.

### 5. Which special method is called under the hood when an object is printed?

**Correct answer:** `__str__()`.

print() obtains a string representation of the object. A class can define __str__() to control that representation.

### 6. What does `print(Menu.dish_of_the_day)` display if the class defines `dish_of_the_day = 'spam'`?

**Correct answer:** `spam`.

dish_of_the_day is a class attribute, so it can be accessed through the class name.

### 7. What does the `self` parameter refer to inside an instance method?

**Correct answer:** The instance of the class that is calling the method.

self gives the method access to the particular object's attributes and other methods.

### 8. How do you create an instance of a class named Person?

**Correct answer:** `Person()` (with any required constructor arguments supplied).

Calling the class creates an instance; Python invokes the initializer as part of that process.

### 9. What happens if `__init__` is defined without the required `self` parameter and the code calls `Dog('Pinky', 3)`?

**Correct answer:** A `TypeError` is raised.

Python automatically passes the new instance as the first argument to an instance initializer. If the method signature does not accept it, the argument count does not match.

### 10. How do you access the `name` attribute of an object named dog?

**Correct answer:** `dog.name`.

Use dot notation to read an object's attribute.

## Answer summary

| Question | Answer |
|---:|---|
| 1 | `class ClassName:` followed by an indented class body, such as `pass`. |
| 2 | To initialize an object's attributes when an instance is created. |
| 3 | Instance attributes belong to a specific object; class attributes belong to the class and are shared by instances. |
| 4 | `spam.menu()`. |
| 5 | `__str__()`. |
| 6 | `spam`. |
| 7 | The instance of the class that is calling the method. |
| 8 | `Person()` (with any required constructor arguments supplied). |
| 9 | A `TypeError` is raised. |
| 10 | `dog.name`. |

---

*Prepared for personal learning and revision.*
