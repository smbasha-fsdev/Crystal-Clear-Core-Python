# Case Sensitivity in Python

## 1. What Is Case Sensitivity?

**Case sensitivity** means that a programming language treats uppercase letters and lowercase letters as different characters.

For example:

- `a` and `A` are different.
- `name` and `Name` are different.
- `python` and `Python` are different.

## 2. Is Python Case-Sensitive?

Yes, **Python is a case-sensitive programming language**.

It means Python treats uppercase and lowercase letters differently when identifying variables, functions, classes, and other identifiers.

## 3. Example 1: Case Sensitivity in Variables

### Program

```python
a = 10
A = 20

print(a)
print(A)
```

**Output:**

```text
10
20
```

### Explanation

- `a` and `A` are two different variable names.
- The variable `a` stores the value `10`.
- The variable `A` stores the value `20`.
- Python treats them as separate variables.

## 4. Example 2: Case Sensitivity in Variable Names

### Program

```python
name = "Basha"

Name = "Python"

print(name)
print(Name)
```

**Output:**

```text
Basha
Python
```

### Explanation

- `name` and `Name` are different identifiers.
- Python does not treat them as the same variable.
- Both variables can store different values.

## 5. Example 3: Case Sensitivity in Functions

### Program

```python
def display():
    print("Hello Python")


def Display():
    print("Welcome to Python")


display()
Display()
```

**Output:**

```text
Hello Python
Welcome to Python
```

### Explanation

- `display()` and `Display()` are two different function names.
- Python treats uppercase and lowercase letters differently.
- Both functions can be defined and called separately.

## 6. Example 4: Case Sensitivity in Keywords

Python keywords are case-sensitive and must be written in their correct lowercase or specified form.

For example:

- `if` is a valid keyword.
- `IF` is not a Python keyword.
- `else` is a valid keyword.
- `Else` is not a Python keyword.
- `True` is a valid Boolean value.
- `true` is not the Python Boolean value.

### Program

```python
if True:
    print("Condition is true")
```

**Output:**

```text
Condition is true
```

## 7. Advantages of Case Sensitivity

1. **More naming flexibility:** We can create identifiers that differ by letter case.
2. **Clear naming conventions:** Programmers can follow naming conventions for variables, functions, and classes.
3. **Consistent syntax:** Python requires identifiers and keywords to be written with the correct letter case.

## 8. Disadvantages of Case Sensitivity

1. **Typing mistakes:** Writing an identifier with the wrong letter case can cause errors.
2. **Confusion:** Beginners may accidentally use uppercase letters instead of lowercase letters.
3. **Name mismatches:** Calling a function or accessing a variable with incorrect capitalization may result in a `NameError`.

## 9. Important Points to Remember

- Python is case-sensitive.
- `a` and `A` are different identifiers.
- `name` and `Name` are different identifiers.
- Function names are case-sensitive.
- Class names are case-sensitive.
- Python keywords must be written with their correct capitalization.
- `True`, `False`, and `None` must use their specified capitalization.

## 10. Conclusion

Python is a case-sensitive programming language because it treats uppercase and lowercase letters as different characters.

Therefore, programmers must use the correct capitalization when declaring and accessing variables, functions, classes, and keywords.
