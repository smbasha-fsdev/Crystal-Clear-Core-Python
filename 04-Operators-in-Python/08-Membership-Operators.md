# Membership Operators in Python

## 1. What Are Membership Operators?

Membership operators are used to check whether a particular value or element exists in a sequence or collection.

Python provides two membership operators:

1. `in`
2. `not in`

They return a Boolean result (`True` or `False`).

**Example:**

```python
numbers = [10, 20, 30, 40]

print(20 in numbers)
```

**Output:**

```text
True
```

**Explanation:**

- `numbers` is a list containing four elements.
- The `in` operator checks whether 20 exists in the list.
- Since 20 is present, the result is `True`.

## 2. Why Do We Need Membership Operators?

Membership operators are used to:

1. Check whether an element exists in a list.
2. Search for a character or substring in a string.
3. Check whether a key exists in a dictionary.
4. Verify whether an item belongs to a collection.
5. Perform input validation and searching operations.

## 3. Types of Membership Operators

| Operator | Name | Description |
|---|---|---|
| `in` | Membership operator | Returns `True` if the specified element is present. |
| `not in` | Negative membership operator | Returns `True` if the specified element is absent. |

## 4. IN Operator

The `in` operator checks whether a specified element is present in a sequence or collection.

If the element is present, it returns `True`; otherwise, it returns `False`.

**Syntax:**

```python
element in collection
```

### Example 1: Checking an Element in a List

```python
numbers = [10, 20, 30, 40]

print(20 in numbers)
print(50 in numbers)
```

**Output:**

```text
True
False
```

**Explanation:**

- 20 exists in the list, so the first result is `True`.
- 50 does not exist in the list, so the second result is `False`.

### Example 2: Checking a Character in a String

```python
name = "Python"

print("P" in name)
print("z" in name)
```

**Output:**

```text
True
False
```

**Explanation:**

- The character `P` exists in the string.
- The character `z` does not exist in the string.

### Example 3: Checking a Substring in a String

```python
language = "Python Programming"

print("Python" in language)
print("Java" in language)
```

**Output:**

```text
True
False
```

The `in` operator can check for a complete substring, not just an individual character.

### Example 4: Checking a Key in a Dictionary

```python
student = {
    "name": "Basha",
    "age": 26,
    "course": "Python"
}

print("name" in student)
print("marks" in student)
```

**Output:**

```text
True
False
```

**Explanation:**

- By default, membership testing in a dictionary checks its keys.
- The key `"name"` exists, so the result is `True`.
- The key `"marks"` does not exist, so the result is `False`.

## 5. NOT IN Operator

The `not in` operator checks whether a specified element is absent from a sequence or collection.

If the element is absent, it returns `True`; otherwise, it returns `False`.

**Syntax:**

```python
element not in collection
```

### Example 1: Checking an Element in a List

```python
numbers = [10, 20, 30, 40]

print(50 not in numbers)
print(20 not in numbers)
```

**Output:**

```text
True
False
```

**Explanation:**

- 50 is not present in the list, so the first result is `True`.
- 20 is present in the list, so the second result is `False`.

### Example 2: Checking a Character in a String

```python
name = "Python"

print("z" not in name)
print("P" not in name)
```

**Output:**

```text
True
False
```

**Explanation:**

- `z` is absent from the string, so the result is `True`.
- `P` is present in the string, so the result is `False`.

### Example 3: Checking a Key in a Dictionary

```python
student = {
    "name": "Basha",
    "age": 26
}

print("marks" not in student)
print("name" not in student)
```

**Output:**

```text
True
False
```

The operator checks whether the specified dictionary key is absent.

## 6. Membership Operators with Different Collections

Membership operators can be used with different Python collections and sequences.

### A. List

```python
numbers = [10, 20, 30]

print(10 in numbers)
```

**Output:**

```text
True
```

### B. Tuple

```python
numbers = (10, 20, 30)

print(20 in numbers)
```

**Output:**

```text
True
```

### C. Set

```python
numbers = {10, 20, 30}

print(30 in numbers)
```

**Output:**

```text
True
```

### D. Dictionary

```python
student = {"name": "Basha", "age": 26}

print("age" in student)
```

**Output:**

```text
True
```

### E. String

```python
language = "Python"

print("th" in language)
```

**Output:**

```text
True
```

## 7. Complete Program Using Membership Operators

**Program:**

```python
# Program: Demonstrate Membership Operators

numbers = [10, 20, 30, 40, 50]

print("Using IN Operator:", 30 in numbers)
print("Using NOT IN Operator:", 60 not in numbers)
```

**Output:**

```text
Using IN Operator: True
Using NOT IN Operator: True
```

**Program Explanation:**

- `numbers` is a list containing five elements.
- `30 in numbers` checks whether 30 exists in the list.
- Since 30 is present, the result is `True`.
- `60 not in numbers` checks whether 60 is absent from the list.
- Since 60 is absent, the result is also `True`.

## 8. Practical Example: Checking Whether a Student Is Present

**Program:**

```python
# Program: Check Student Attendance

students = ["Basha", "Ravi", "Kiran", "Arun"]

name = "Ravi"

if name in students:
    print("Student is present")
else:
    print("Student is absent")
```

**Output:**

```text
Student is present
```

**Explanation:**

1. The `students` list contains four names.
2. The variable `name` contains `"Ravi"`.
3. The `in` operator checks whether `"Ravi"` exists in the list.
4. Since the name is present, the condition becomes `True`.
5. Therefore, the `if` block executes.

## 9. Important Points to Remember

1. Python provides two membership operators: `in` and `not in`.
2. `in` checks whether an element is present.
3. `not in` checks whether an element is absent.
4. Membership operators return Boolean values.
5. They work with strings, lists, tuples, sets, and dictionaries.
6. In dictionaries, membership testing checks keys by default, not values.
7. String membership is case-sensitive.
8. Membership checks in sets and dictionaries are generally efficient.
9. Membership operators are useful in searching and validation operations.

## 10. Conclusion

Membership operators are used to check whether a particular element exists in a sequence or collection.

The two membership operators in Python are `in` and `not in`. They are commonly used in searching, validation, and conditional statements.
