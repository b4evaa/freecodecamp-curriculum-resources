🐍 GitHub & Markdown: A Beginner’s Technical Documentation Guide

A practical guide to organising GitHub repositories, creating files and writing clean Markdown documentation.

⸻

1. 📁 Understanding GitHub Repository Structure

A repository is essentially a project folder. It contains files and directories that organise your work.

**Example:**

```text
my-repository/
│
├── README.md
├── Labs/
│   ├── Python-Basics.md
│   └── Loops.md
│
├── Certification-Projects/
│   └── Project-Name/
│       ├── main.py
│       └── README.md
│
└── Reviews/
    └── Course-Review.md
```

Creating a folder using GitHub in your browser

1. Open your repository.
2. Select Add file.
3. Choose Create new file.
4. In the filename field, type the folder name, followed by /, and then the filename.

For example:

Labs/Python-Basics.md

5. Add content to the file.
6. Scroll down and commit your changes.

Important: GitHub does not store empty folders. A folder is created when you add a file inside it.

⸻

2. 📄 Creating and Naming Files

File extensions tell your computer what type of file it is.

Extension	Purpose
.py	Python source code
.md	Markdown documentation
.txt	Plain text
.html	HTML webpages
.css	Stylesheets
.js	JavaScript
.json	Structured data
.csv	Tabular data

Naming conventions

Use descriptive names that communicate the file’s purpose.

Good examples:

* Python-Basics.md
* Build-a-User-Configuration-Manager.md
* main.py

Avoid vague names such as:

* file1.md
* stuff.py
* newdocument.md

For multi-word filenames, hyphens make names easier to read.

⸻

3. ✏️ Editing Files on GitHub

To edit an existing file:

1. Open the file in your repository.
2. Select the pencil icon.
3. Make your changes.
4. Preview the Markdown if applicable.
5. Commit your changes.

GitHub’s Markdown editor allows you to switch between editing and previewing your document.

Tip: Preview your Markdown before committing. This helps you catch formatting errors early.

⸻

4. 💜 Markdown Fundamentals

Markdown is a lightweight markup language used to format text. It allows you to create structured documentation without needing HTML.

4.1 Headings

Use the # symbol to create headings.

Markdown syntax:

# Main Heading
## Section Heading
### Subsection Heading
#### Smaller Heading

The number of hash symbols determines the heading level.

4.2 Text formatting

Formatting	Markdown syntax	Result
Bold	**text**	text
Italic	*text*	text
Bold and italic	***text***	text
Strikethrough	~~text~~	text
Inline code	`code`	code

4.3 Lists

Unordered lists use hyphens, asterisks or plus signs.

- Python
- Java
- JavaScript

Ordered lists use numbers.

1. Install Python.
2. Write your code.
3. Run your program.

Nested lists organise information underneath a parent item.

- Programming
  - Python
  - Java
  - JavaScript
- Web Development
  - HTML
  - CSS

4.4 Tables

Tables organise information into rows and columns.

Markdown syntax:

| Concept | Description |
| :--- | :--- |
| Variables | Store data values. |
| Functions | Organise reusable code. |
| Loops | Repeat instructions. |

Understanding the syntax:

* | separates columns.
* --- creates the header separator.
* :--- aligns text to the left.
* :---: centres text.
* ---: aligns text to the right.

The table should not be placed inside a Python code block. Use a normal Markdown code block only when you want to display the syntax itself.

4.5 Links

Use Markdown links to direct readers to another webpage or resource.

[Visit GitHub](https://github.com)

You can also link to another file in your repository:

[View the Python project](./main.py)

4.6 Images

Use the following syntax to display an image:

![Description of image](image-url)

The text inside the square brackets is alternative text. It describes the image and improves accessibility.

4.7 Blockquotes

Use > to create a blockquote.

> Documentation is an important part of software development.

4.8 Horizontal rules

Use three hyphens to create a horizontal divider.

---

This is useful for separating major sections of a document.

4.9 Checklists

Markdown supports task lists.

- [x] Complete Python basics
- [x] Learn functions
- [ ] Learn object-oriented programming

[x] represents a completed task, while [ ] represents an incomplete task.

⸻

5. 🐍 Code Blocks and Syntax Highlighting

Code blocks allow you to display code without Markdown interpreting it as ordinary text.

They are created using three backticks before and after the code.

5.1 Python code blocks

Add python immediately after the opening backticks to enable Python syntax highlighting.

Markdown syntax:

```python
name = "Python"
print(name)
```

Rendered result:

name = "Python"
print(name)

5.2 Plain-text output

Use text when displaying terminal output or other plain-text results.

Markdown syntax:

```text
Hello, Python!
```

Rendered result:

Hello, Python!

5.3 Other programming languages

You can specify different languages to enable their respective syntax highlighting.

Language	Code fence
Python	python
JavaScript	javascript
HTML	html
CSS	css
Java	java
SQL	sql
Bash	bash
JSON	json
YAML	yaml

Remember: The language identifier goes immediately after the opening three backticks.

⸻

6. 🎨 Creating a Consistent Documentation Style

Good documentation should be easy to navigate, visually organised and readable.

A few useful practices:

* Use one main heading for the document title.
* Use consistent heading levels for sections and subsections.
* Use emojis sparingly to distinguish major sections.
* Use tables when comparing related information.
* Use code blocks for programming examples.
* Use bullet points for short explanations.
* Leave blank lines between Markdown elements.

Example documentation layout

# 🐍 Python Functions
## Introduction
A function is a reusable block of code.
## Syntax
```python
def greet():
    print("Hello!")
```
Example

```python
greet()
```
Output

```python
Hello!
```
Key Takeaways

* Functions help organise code.
* Functions can accept parameters.
* Functions can return values.

---
## 7. 🧠 Writing Technical Documentation
Technical documentation explains how something works, how to use it or how it was developed.
Different files serve different purposes.
| Document | Purpose |
| :--- | :--- |
| `README.md` | Introduces the project and explains its contents. |
| `Walkthrough.md` | Explains the implementation step by step. |
| `main.py` | Contains the actual Python code. |
| `CONTRIBUTING.md` | Explains how others can contribute. |
| `LICENSE` | Specifies permissions and conditions for using the work. |
### A useful walkthrough structure
When documenting a programming project, consider this structure:
1. **Introduction:** What does the project do?
2. **Requirements:** What was the project expected to achieve?
3. **Concepts:** Which programming concepts are involved?
4. **Implementation:** Explain the code step by step.
5. **Testing:** Show how the solution was tested.
6. **Output:** Include the expected result.
7. **Takeaways:** Summarise what was learned.
Keep explanations focused. Readers should be able to understand the project without having to read an unnecessarily long document.
---
## 8. 🚀 Committing Changes to GitHub
A commit records a change made to your repository.
When committing, include a short message describing what you changed.
**Examples:**
| Commit message | When to use it |
| :--- | :--- |
| `Add Python basics lab` | Adding a new lab |
| `Update project README` | Editing documentation |
| `Add project walkthrough` | Adding a walkthrough |
| `Fix Markdown formatting` | Correcting formatting |
| `Organise project files` | Restructuring folders |
A useful commit message should be short, descriptive and specific.
### Before committing
- [ ] Check the filename.
- [ ] Check the folder location.
- [ ] Preview your Markdown.
- [ ] Check your code blocks.
- [ ] Check links and tables.
- [ ] Write a descriptive commit message.
---
## 🎉 Final Takeaway
GitHub and Markdown are valuable tools for organising, documenting and sharing programming work.
Learning to write code is one part of becoming a developer. Learning to structure projects, explain implementations and maintain readable documentation is another.
**The goal is not just to write code. It is to create work that other people can understand, navigate and build upon.** 🐍💜
