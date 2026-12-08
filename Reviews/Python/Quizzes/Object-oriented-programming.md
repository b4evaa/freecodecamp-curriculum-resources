# Object-Oriented Programming — Quiz and Solutions

Solutions to the supplied 20-question quiz on OOP concepts, inheritance, abstraction, encapsulation, properties, and name mangling.

> **Study note:** These are independent study notes prepared from the supplied quiz and topic review. They are not an official freeCodeCamp answer key.

## Questions and explanations

### 1. What serves as the blueprint for creating objects?

**Correct answer:** Classes.

A class defines the attributes and methods that its instances can have.

### 2. Which Python module is used to implement abstract classes?

**Correct answer:** `abc`.

Python's abc module provides tools such as ABC and abstractmethod for defining abstract base classes.

### 3. What defines the data and behaviors of an object?

**Correct answer:** Attributes and methods.

Attributes represent data or state; methods define behavior.

### 4. What is single inheritance?

**Correct answer:** A child class inheriting attributes and methods from one parent class.

Single inheritance means one direct base class. Multiple inheritance involves more than one base class.

### 5. Which option is NOT one of the key principles of OOP: abstraction, encapsulation, DRY, or inheritance?

**Correct answer:** DRY (Don't Repeat Yourself).

Abstraction, encapsulation, inheritance, and polymorphism are commonly taught OOP principles. DRY is a broader software-design principle.

### 6. What is the difference between a single leading underscore and a double leading underscore on an attribute or method?

**Correct answer:** A single underscore is a convention for internal use; a double underscore triggers name mangling.

A name such as _value signals that it is intended for internal use. A name such as __value is transformed using the class name to reduce accidental name clashes in subclasses. Neither is absolute privacy.

### 7. Which OOP concept hides complex implementation details and exposes essential features?

**Correct answer:** Abstraction.

Abstraction presents the important interface while hiding unnecessary implementation detail.

### 8. Which decorator is used to create a setter for a property?

**Correct answer:** `@property_name.setter`.

The setter decorator attaches a setter method to an existing property, for example `@age.setter`.

### 9. Which OOP concept hides an object's internal state behind a public interface?

**Correct answer:** Encapsulation.

Encapsulation groups data and behavior and controls how outside code interacts with an object's state.

### 10. What is a getter?

**Correct answer:** A method that retrieves or returns the value of an attribute.

A getter provides access to an attribute's value. With a property, it can be accessed using dot notation.

### 11. What is a setter?

**Correct answer:** A method that sets or updates the value of an attribute.

A setter controls how a property's value is assigned or validated.

### 12. What lets you delete a value managed by a property getter and setter?

**Correct answer:** A deleter.

A property can also define a deleter using the `@property_name.deleter` decorator.

### 13. What promotes code reuse, creates clear hierarchies, and allows behavior to be customized without rewriting everything?

**Correct answer:** Inheritance.

A child class can reuse and extend behavior from a parent class.

### 14. What is the correct syntax for inheritance?

**Correct answer:** `class Child(Parent):`.

The parent class name appears in parentheses after the child class name.

### 15. What connects getters and setters in Python's property pattern?

**Correct answer:** Properties.

The @property decorator defines the getter, and decorators such as @name.setter and @name.deleter attach related behavior.

### 16. What is the process called when Python internally renames a double-underscore attribute using the class name?

**Correct answer:** Name mangling.

For example, __value in class Example is internally transformed to a name resembling _Example__value.

### 17. Which function lets a child class invoke a method from its parent class?

**Correct answer:** `super()`.

super() provides a proxy for accessing methods in the next class in the method resolution order, commonly the parent implementation.

### 18. What best describes polymorphism?

**Correct answer:** Different classes can use the same method name while performing different actions when the method is called.

Polymorphism lets code use a shared interface while objects provide their own behavior.

### 19. Why does Python mangle double-underscore attribute names?

**Correct answer:** To help prevent accidental attribute or method name clashes in subclasses.

Name mangling is primarily a collision-avoidance mechanism, not a way to make attributes completely inaccessible.

### 20. Why are properties often used instead of explicit getter and setter method calls?

**Correct answer:** They allow attribute-like access with dot notation while still running getter or setter logic.

Properties provide a clean interface such as `person.age` while allowing validation or other logic behind the scenes.

## Answer summary

| Question | Answer |
|---:|---|
| 1 | Classes. |
| 2 | `abc`. |
| 3 | Attributes and methods. |
| 4 | A child class inheriting attributes and methods from one parent class. |
| 5 | DRY (Don't Repeat Yourself). |
| 6 | A single underscore is a convention for internal use; a double underscore triggers name mangling. |
| 7 | Abstraction. |
| 8 | `@property_name.setter`. |
| 9 | Encapsulation. |
| 10 | A method that retrieves or returns the value of an attribute. |
| 11 | A method that sets or updates the value of an attribute. |
| 12 | A deleter. |
| 13 | Inheritance. |
| 14 | `class Child(Parent):`. |
| 15 | Properties. |
| 16 | Name mangling. |
| 17 | `super()`. |
| 18 | Different classes can use the same method name while performing different actions when the method is called. |
| 19 | To help prevent accidental attribute or method name clashes in subclasses. |
| 20 | They allow attribute-like access with dot notation while still running getter or setter logic. |

---

*Prepared for personal learning and revision.*
