# Identity Operators in Python

## 1. What Are Identity Operators?

Identity operators are used to check whether two variables refer to the same object in memory.

Python provides two identity operators:

1. `is`
2. `is not`

They return Boolean values (`True` or `False`).

**Example:**

```python
a = [10, 20, 30]
b = a

print(a is b)
```

**Output:**

```text
True
```

**Explanation:**

- `a` refers to a list object.
- `b = a` makes `b` refer to the same list object.
- The `is` operator checks whether both variables refer to the same object.
- Therefore, the result is `True`.

## 2. Why Do We Need Identity Operators?

Identity operators are used to:

1. Check whether two variables refer to the same object.
2. Determine whether two references point to one object.
3. Check whether a variable contains `None`.
4. Understand object references in Python.
5. Avoid confusing object identity with value equality.

## 3. Types of Identity Operators

| Operator | Name | Description |
|---|---|---|
| `is` | Identity operator | Returns `True` if both operands refer to the same object. |
| `is not` | Negative identity operator | Returns `True` if both operands refer to different objects. |

## 4. IS Operator

The `is` operator checks whether two variables refer to the same object.

If both variables refer to the same object, it returns `True`; otherwise, it returns `False`.

**Syntax:**

```python
variable1 is variable2
```

### Example 1: Both Variables Refer to the Same Object

```python
a = [10, 20, 30]
b = a

print(a is b)
```

**Output:**

```text
True
```

**Explanation:**

- `a` refers to a list object.
- `b = a` assigns the same object reference to `b`.
- Both variables refer to the same object.
- Therefore, `a is b` returns `True`.

### Example 2: Two Different List Objects

```python
a = [10, 20, 30]
b = [10, 20, 30]

print(a is b)
```

**Output:**

```text
False
```

**Explanation:**

- `a` refers to one list object.
- `b` refers to another list object.
- Both lists contain the same values.
- However, they are two separate objects.
- Therefore, `a is b` returns `False`.

## 5. IS NOT Operator

The `is not` operator checks whether two variables refer to different objects.

If both variables refer to different objects, it returns `True`; otherwise, it returns `False`.

**Syntax:**

```python
variable1 is not variable2
```

### Example 1: Different Objects

```python
a = [10, 20, 30]
b = [10, 20, 30]

print(a is not b)
```

**Output:**

```text
True
```

**Explanation:**

- `a` and `b` refer to two different list objects.
- Their contents are equal, but their identities are different.
- Therefore, `a is not b` returns `True`.

### Example 2: Same Object

```python
a = [10, 20, 30]
b = a

print(a is not b)
```

**Output:**

```text
False
```

**Explanation:**

- Both variables refer to the same list object.
- Therefore, the `is not` operator returns `False`.

## 6. Difference Between Equality (==) and Identity (is)

This is one of the most important concepts in Python.

The equality operator (`==`) checks whether two objects have equal values.

The identity operator (`is`) checks whether two variables refer to the same object.

**Example:**

```python
a = [10, 20, 30]
b = [10, 20, 30]

print(a == b)
print(a is b)
```

**Output:**

```text
True
False
```

**Explanation:**

- `a == b` returns `True` because both lists contain the same elements.
- `a is b` returns `False` because the variables refer to two different list objects.

### Comparison Table

| Equality (`==`) | Identity (`is`) |
|---|---|
| Checks whether values are equal. | Checks whether objects are identical. |
| Compares values according to the objects' equality behavior. | Compares object identity. |
| Two different objects can be equal. | Two different objects are not identical. |
| Example: `a == b` | Example: `a is b` |

## 7. Identity Operators with None

In Python, `None` represents the absence of a value.

The recommended way to check whether a variable contains `None` is to use the `is` operator.

**Example:**

```python
result = None

print(result is None)
```

**Output:**

```text
True
```

**Explanation:**

- `result` refers to the special `None` object.
- `result is None` checks whether it is that exact object.
- Therefore, the result is `True`.

**Another Example:**

```python
result = 100

print(result is None)
```

**Output:**

```text
False
```

The variable does not contain `None`, so the result is `False`.

## 8. Practical Example Using Identity Operators

**Program: Checking Whether Two Variables Refer to the Same Object**

```python
# Program: Demonstrate Object Identity

a = [10, 20, 30]
b = a
c = [10, 20, 30]

print("a is b:", a is b)
print("a is c:", a is c)

print("a is not b:", a is not b)
print("a is not c:", a is not c)
```

**Output:**

```text
a is b: True
a is c: False
a is not b: False
a is not c: True
```

**Program Explanation:**

1. `a` refers to a list object.
2. `b = a` makes `b` refer to the same list object.
3. `c` is assigned a separately created list object with the same elements.
4. `a is b` returns `True` because both variables refer to the same object.
5. `a is c` returns `False` because they refer to different objects.
6. `a is not b` returns `False` because both refer to the same object.
7. `a is not c` returns `True` because they refer to different objects.

## 9. Important Points to Remember

1. Python provides two identity operators: `is` and `is not`.
2. Identity operators check whether two variables refer to the same object.
3. `is` returns `True` when both operands refer to the same object.
4. `is not` returns `True` when both operands refer to different objects.
5. `==` checks equality, whereas `is` checks identity.
6. Two different objects can contain equal values.
7. The recommended way to check for `None` is `is None` or `is not None`.
8. Do not depend on the identity of equal integers or strings because Python may reuse or cache certain objects as an implementation optimization.

## 10. Conclusion

Identity operators are used to determine whether two variables refer to the same object in Python.

The two identity operators are `is` and `is not`.

Understanding identity operators helps us distinguish between object identity and value equality, which is an important concept in Python programming.
