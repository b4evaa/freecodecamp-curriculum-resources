🐍 Build a User Configuration Manager

A beginner-friendly Python walkthrough

💜 Project: freeCodeCamp Python Certification
🎯 Goal: Learn how to use Python dictionaries, functions and conditional logic to manage user settings.

⸻

🌱 1. What are we building?

A User Configuration Manager allows us to manage application settings.

For example, imagine an application where users can customise:

Setting	Value
Theme	Dark
Notifications	Enabled
Volume	High

Our program can perform four operations:

* 🟢 Add a new setting.
* 🔵 Update an existing setting.
* 🔴 Delete a setting.
* 🟣 View all available settings.

These operations are commonly known as CRUD:

* Create
* Read
* Update
* Delete

🧰 2. Understanding the data structure

We use a Python dictionary to store our settings.

test_settings = {
    "theme": "Dark",
    "Notifications": "Enabled",
    "Volume": "High"
}

A dictionary stores information in key: value pairs.

* Key: The name of the setting.
* Value: The information associated with that setting.

For example:

"theme": "Dark"

Here, "theme" is the key and "Dark" is its value.

This structure makes dictionaries useful when we need to retrieve and modify information using identifiable names.


🟢 3. Adding a setting — add_setting()

```python
def add_setting(settings, setting_pair):
    key, value = setting_pair
    if key.lower() in settings:
        return f"Setting '{key.lower()}' already exists! Cannot add a new setting with this name."
    else:
        settings[key.lower()] = value.lower()
        return f"Setting '{key.lower()}' added with value '{value.lower()}' successfully!"
```
Let’s break it down.

① Define the function

```python
def add_setting(settings, setting_pair):
```
def creates a function.

The function accepts two parameters:

* settings: The dictionary we want to modify.
* setting_pair: The new setting we want to add.

② Unpack the tuple

```python
key, value = setting_pair
```
This is called tuple unpacking.

If setting_pair contains:

```python
("Language", "English")
```

Python assigns "Language" to key and "English" to value.

③ Check whether the key already exists

```python
if key.lower() in settings:
```

.lower() converts the key to lowercase.

The in operator checks whether that key already exists in the dictionary.

This prevents duplicate settings.

④ Add the setting

```python
settings[key.lower()] = value.lower()
```

If the key doesn’t exist, we add a new key-value pair.

We also convert both the key and value to lowercase.

💡 Key takeaway: Dictionary assignment allows us to create new entries using dictionary[key] = value.


🔵 4. Updating a setting — update_setting()

```python
def update_setting(settings, setting_pair):
    if not setting_pair[0].lower() in settings:
        return f"Setting '{setting_pair[0].lower()}' does not exist! Cannot update a non-existing setting."
    else:
        settings[setting_pair[0].lower()] = setting_pair[1].lower()
        return f"Setting '{setting_pair[0].lower()}' updated to '{setting_pair[1].lower()}' successfully!"
```

This function changes the value of an existing setting.

① Check whether the setting exists

```python
if not setting_pair[0].lower() in settings:
```

Here we use:

* [0] to access the first element of the tuple (the key).
* .lower() to normalise the key.
* not to reverse the condition.

If the key doesn’t exist, the function returns an error message.

② Update the value

```python
settings[setting_pair[0].lower()] = setting_pair[1].lower()
```
We access the existing dictionary key and assign it a new value.

Unlike adding a new key, assigning a value to an existing key replaces its previous value.

💡 Key takeaway: You can update dictionary entries through assignment.



🔴 5. Deleting a setting — delete_setting()

```python
def delete_setting(settings, key):
    key = key.lower()
    if key in settings.keys():
        settings.pop(key)
        return f"Setting '{key}' deleted successfully!"
    else:
        return "Setting not found!"
```
This function removes a setting from the dictionary.

① Normalise the key
```python
key = key.lower()
```
We convert the key to lowercase so that the lookup uses the expected format.

② Check whether the key exists
```python
if key in settings.keys():
```
.keys() gives us the dictionary’s keys.

The in operator checks whether the requested key is present.

③ Remove the setting
```python
settings.pop(key)
```
.pop() removes the specified key-value pair from the dictionary.

If the key doesn’t exist, we return "Setting not found!" instead of attempting to remove it.

💡 Key takeaway: .pop() is a useful dictionary method for removing entries.



🟣 6. Viewing settings — view_settings()

```python
def view_settings(test_settings):
    if not test_settings:
        return "No settings available."
    else:
        line = "Current User Settings:\n"
        for key, value in test_settings.items():
            line += f"{key.capitalize()}: {value.lower()}\n"
        return line
```
This function displays the dictionary contents in a readable format.

### ① Check whether the dictionary is empty

```python

if not test_settings:

```

An empty dictionary evaluates to `False` in a Boolean context.

Using `not` reverses that result, so the condition becomes `True` when the dictionary is empty.

### ② Create the heading

```python

line = "Current User Settings:\n"

```

We initialise a string containing our heading.

`\n` represents a newline character.

### ③ Iterate through the dictionary

```python

for key, value in test_settings.items():

```

`.items()` gives us the dictionary's key-value pairs.

The `for` loop processes each pair individually.

### ④ Format the output

```python

line += f"{key.capitalize()}: {value.lower()}\n"

```

A few things are happening here:

- `+=` appends text to our existing string.

- `f""` allows us to insert variables into a string.

- `.capitalize()` capitalises the first character of the key.

- `.lower()` converts the value to lowercase.

- `\n` moves the next entry onto a new line.

### ⑤ Return the finished string

```python

return line

```

The function returns the completed formatted string.

💡 **Key takeaway:** `.items()` makes it easy to
⸻

🖥️ 7. Testing the program

We create a dictionary containing sample settings:

```python
test_settings = {
    "theme": "Dark",
    "Notifications": "Enabled",
    "Volume": "High"
}
```
Then we call our function:
```python
print(view_settings(test_settings))
```
Notice that we use print() around the function call.

* return sends the result back from a function.
* print() displays information in the terminal.
```python
Expected output

Current User Settings:
Theme: dark
Notifications: enabled
Volume: high
```
And there we have it! Our dictionary has been formatted into a readable settings summary.



## 🧠 8. Python concepts covered

| Concept | What it does |
| :--- | :--- |
| Functions | Organise reusable blocks of code. |
| Dictionaries | Store data in key-value pairs. |
| Tuples | Store ordered collections of values. |
| Conditionals | Allow programs to make decisions. |
| Loops | Repeat instructions over a collection. |
| String methods | Manipulate and format text. |
| Dictionary methods | Access, modify and remove dictionary data. |
| `return` | Sends a result back from a function. |
| `print()` | Displays information in the terminal. |


🎉 Final takeaway

This project demonstrates how a few fundamental Python concepts can work together to create something practical.

The most important thing isn’t memorising every line of code. It’s understanding why each operation is performed and how the different Python features work together.

Keep experimenting, keep asking questions, and most importantly, keep coding! 🐍💜

Happy learning!
