# Assignment Operators in Python

## 1. What Are Assignment Operators?

Assignment operators are used to assign values or objects to variables.

The most basic assignment operator in Python is the equal to symbol (`=`).

**Example:**

```python
a = 10

print(a)
```

**Output:**

```text
10
```

**Explanation:**

- `a` is a variable.
- `=` is the assignment operator.
- `10` is the value assigned to variable `a`.

## 2. Why Do We Need Assignment Operators?

Assignment operators are used to:

1. Store values in variables.
2. Initialize variables.
3. Update variable values.
4. Store the results of calculations.
5. Make programs easier to write and understand.

## 3. Types of Assignment Operators

Python provides the basic assignment operator and several augmented assignment operators.

For our notes, we will study them in two sections:

1. Basic Assignment Operator (`=`)
2. Augmented Assignment Operators (`+=`, `-=`, etc.)

## 4. Basic Assignment Operator (=)

The assignment operator (`=`) assigns the value on its right-hand side to the target on its left-hand side.

**Syntax:**

```python
variable = value
```

**Example 1: Assigning an Integer**

```python
a = 100

print(a)
```

**Output:**

```text
100
```

**Example 2: Assigning a String**

```python
name = "Python"

print(name)
```

**Output:**

```text
Python
```

**Example 3: Assigning the Result of an Expression**

```python
a = 10
b = 20

result = a + b

print(result)
```

**Output:**

```text
30
```

**Explanation:**

- Python evaluates the expression `a + b`.
- The result is 30.
- The value 30 is assigned to `result`.

## 5. Assigning Values to Multiple Variables

Python allows us to assign values to multiple variables in a single statement.

### A. Multiple Assignment

Different values can be assigned to different variables in one statement.

**Syntax:**

```python
variable1, variable2, variable3 = value1, value2, value3
```

**Example:**

```python
a, b, c = 10, 20, 30

print(a)
print(b)
print(c)
```

**Output:**

```text
10
20
30
```

### B. Chained Assignment

The same value can be assigned to multiple variables in a single statement.

**Syntax:**

```python
variable1 = variable2 = variable3 = value
```

**Example:**

```python
a = b = c = 100

print(a)
print(b)
print(c)
```

**Output:**

```text
100
100
100
```

## 6. Difference Between Assignment (=) and Equal To (==)

Both symbols look similar, but they perform different operations.

| Operator | Name | Purpose |
|---|---|---|
| `=` | Assignment operator | Assigns a value to a variable or target. |
| `==` | Equality comparison operator | Checks whether two values are equal. |

**Example:**

```python
a = 10
b = 10

print(a == b)
```

**Output:**

```text
True
```

**Explanation:**

- `a = 10` assigns 10 to variable `a`.
- `b = 10` assigns 10 to variable `b`.
- `a == b` compares both values.
- Since both values are equal, the result is `True`.

## 7. Important Points to Remember

1. The `=` symbol is the basic assignment operator in Python.
2. Assignment stores an object reference in a variable.
3. The right-hand side is evaluated before assignment takes place.
4. Python supports assigning values to multiple variables.
5. Python also supports chained assignment.
6. `=` and `==` are different operators.
7. Assignment does not mean that the variable permanently belongs to one data type.

## 8. Conclusion

The assignment operator is used to assign values or objects to variables in Python.

It is one of the most frequently used operators because variables are required to store and work with data in programs.
