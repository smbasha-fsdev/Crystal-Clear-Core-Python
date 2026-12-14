
# Program: Combining Arithmetic, Relational, Logical and Assignment Operators

# Assignment
x = 2
y = 5

# Expression 1: Arithmetic + Relational + Logical
expr1 = (10 + 4 * 3 - 6 / 2 > 15) and (25 // 4 + 17 % 5 < 12) or (2 ** 3 == 8)

# Expression 2: Arithmetic + Relational + Logical
expr2 = not (14 % 4 != 2) and (30 // 7 + 3 >= 7) or (5 * 2 - 4 <= 5)

# Expression 3: Assignment variables + Arithmetic + Relational + Logical
expr3 = (x + 9 * 2 // 3 >= 7) and not (x ** 2 - 1 != 3) or (y / 2 + 4 % 3 < 2)

# Displaying results
print("Expression 1:", expr1)
print("Expression 2:", expr2)
print("Expression 3:", expr3)



# Combined Operator Expressions in Python

## 1. Problem Statement

Write a Python program that demonstrates the combined usage of the following four categories of operators in different expressions:

1. Arithmetic Operators
2. Relational Operators
3. Logical Operators
4. Assignment Operators

The program must contain multiple expressions combining these operators and display the final Boolean result of each expression.

## 2. Operators Used

### Arithmetic Operators

| Operator | Description |
|---|---|
| `+` | Addition |
| `-` | Subtraction |
| `*` | Multiplication |
| `/` | Division |
| `//` | Floor Division |
| `%` | Modulus |
| `**` | Exponentiation |

### Relational Operators

| Operator | Description |
|---|---|
| `>` | Greater than |
| `<` | Less than |
| `==` | Equal to |
| `!=` | Not equal to |
| `>=` | Greater than or equal to |
| `<=` | Less than or equal to |

### Logical Operators

| Operator | Description |
|---|---|
| `and` | Logical AND |
| `or` | Logical OR |
| `not` | Logical NOT |

### Assignment Operator

| Operator | Description |
|---|---|
| `=` | Assignment |

## 3. Complete Python Program

**File name:** `Operators_Combined_Expressions.py`

```python
# Program: Combining Arithmetic, Relational, Logical and Assignment Operators

# Assignment
x = 2
y = 5

# Expression 1: Arithmetic + Relational + Logical
expr1 = (10 + 4 * 3 - 6 / 2 > 15) and (25 // 4 + 17 % 5 < 12) or (2 ** 3 == 8)

# Expression 2: Arithmetic + Relational + Logical
expr2 = not (14 % 4 != 2) and (30 // 7 + 3 >= 7) or (5 * 2 - 4 <= 5)

# Expression 3: Assignment variables + Arithmetic + Relational + Logical
expr3 = (x + 9 * 2 // 3 >= 7) and not (x ** 2 - 1 != 3) or (y / 2 + 4 % 3 < 2)

# Displaying results
print("Expression 1:", expr1)
print("Expression 2:", expr2)
print("Expression 3:", expr3)
```

## 4. Output

```text
Expression 1: True
Expression 2: True
Expression 3: True
```

## 5. Step-by-Step Evaluation

### Expression 1

```python
expr1 = (10 + 4 * 3 - 6 / 2 > 15) and (25 // 4 + 17 % 5 < 12) or (2 ** 3 == 8)
```

**Step 1: Evaluate Arithmetic Operations**

First bracket:

```text
10 + 4 * 3 - 6 / 2
10 + 12 - 3.0
22 - 3.0
19.0
```

Second bracket:

```text
25 // 4 + 17 % 5
6 + 2
8
```

Third bracket:

```text
2 ** 3
8
```

**Step 2: Evaluate Relational Operations**

```text
19.0 > 15  → True
8 < 12     → True
8 == 8     → True
```

**Step 3: Evaluate Logical Operations**

```text
True and True or True
True and True
True
```

**Final Result:**

```text
Expression 1: True
```

### Expression 2

```python
expr2 = not (14 % 4 != 2) and (30 // 7 + 3 >= 7) or (5 * 2 - 4 <= 5)
```

**Step 1: Evaluate Arithmetic Operations**

First bracket:

```text
14 % 4
2
```

Second bracket:

```text
30 // 7 + 3
4 + 3
7
```

Third bracket:

```text
5 * 2 - 4
10 - 4
6
```

**Step 2: Evaluate Relational Operations**

```text
2 != 2  → False
7 >= 7  → True
6 <= 5  → False
```

**Step 3: Evaluate Logical Operations**

```text
not False and True or False
True and True or False
True and True
True
```

**Final Result:**

```text
Expression 2: True
```

### Expression 3

Given:

```python
x = 2
y = 5
```

Expression:

```python
expr3 = (x + 9 * 2 // 3 >= 7) and not (x ** 2 - 1 != 3) or (y / 2 + 4 % 3 < 2)
```

**Step 1: Evaluate Arithmetic Operations**

First bracket:

```text
x + 9 * 2 // 3
2 + 9 * 2 // 3
2 + 18 // 3
2 + 6
8
```

Second bracket:

```text
x ** 2 - 1
2 ** 2 - 1
4 - 1
3
```

Third bracket:

```text
y / 2 + 4 % 3
5 / 2 + 1
2.5 + 1
3.5
```

**Step 2: Evaluate Relational Operations**

```text
8 >= 7  → True
3 != 3  → False
3.5 < 2 → False
```

**Step 3: Evaluate Logical Operations**

```text
True and not False or False
True and True or False
True and True
True
```

**Final Result:**

```text
Expression 3: True
```

## 6. Operator Coverage

| Operator Category | Operators Used |
|---|---|
| Arithmetic | `+`, `-`, `*`, `/`, `//`, `%`, `**` |
| Relational | `>`, `<`, `==`, `!=`, `>=`, `<=` |
| Logical | `and`, `or`, `not` |
| Assignment | `=` |

## 7. Important Points to Remember

1. Arithmetic operations are evaluated before relational comparisons.
2. Relational operations produce Boolean results.
3. Logical operators combine or modify Boolean results.
4. Assignment operators assign values to variables.
5. Parentheses make the intended grouping of expressions clear.
6. Python evaluates `and` before `or` when parentheses do not specify another grouping.
7. The `/` operator performs division and returns a floating-point result.
8. The `//` operator performs floor division.

**Note:** Assignment is demonstrated through the variable assignments and expression-result assignments. The assignment operator `=` does not itself produce a Boolean result.

## 8. Conclusion

This program demonstrates how arithmetic, relational, logical, and assignment operators can be used together in Python expressions.

By evaluating each expression step by step, we can understand how Python processes arithmetic calculations, comparisons, and logical conditions to produce the final result.
