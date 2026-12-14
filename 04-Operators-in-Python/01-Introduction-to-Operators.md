# Introduction to Operators in Python

## 1. What Is an Operator?

An operator is a special symbol or keyword used to perform a specific operation on one or more values or variables.

**Example:**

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

- `a` and `b` are operands.
- `+` is an operator.
- The `+` operator performs addition.
- `result` stores the calculated value.

## 2. What Is an Operand?

An operand is a value or variable on which an operator performs an operation.

**Example:**

```python
a = 10
b = 20

result = a + b
```

Here:
- `a` is an operand.
- `b` is an operand.
- `+` is an operator.

## 3. Why Do We Need Operators?

Operators are used to perform different types of operations in Python programs.

We need operators for:

1. Performing mathematical calculations.
2. Comparing two values.
3. Combining multiple conditions.
4. Assigning values to variables.
5. Performing bit-level operations.
6. Checking whether a value exists in a sequence.
7. Checking whether two references point to the same object.

## 4. Types of Operators in Python

Python provides the following major categories of operators:

1. Arithmetic Operators
2. Relational (Comparison) Operators
3. Logical Operators
4. Assignment Operators
5. Compound Assignment Operators
6. Bitwise Operators
7. Membership Operators
8. Identity Operators

## 5. Operators and Their Categories

| Category | Purpose | Examples |
|---|---|---|
| Arithmetic | Performs mathematical calculations | `+`, `-`, `*`, `/` |
| Relational | Compares two values | `==`, `!=`, `>`, `<` |
| Logical | Combines or reverses conditions | `and`, `or`, `not` |
| Assignment | Assigns a value to a variable | `=` |
| Compound Assignment | Performs an operation and assigns the result | `+=`, `-=`, `*=` |
| Bitwise | Performs operations on integer bits | `&`, `|`, `^` |
| Membership | Checks whether an element exists in a sequence or collection | `in`, `not in` |
| Identity | Checks whether two references point to the same object | `is`, `is not` |

## 6. Classification Based on Number of Operands

Operators can also be classified based on the number of operands they use.

### A. Unary Operator

An operator that operates on a single operand is called a unary operator.

**Example:**

```python
a = 10

result = -a

print(result)
```

**Output:**

```text
-10
```

**Explanation:**

- `-` is a unary minus operator in this example.
- It operates on only one operand, `a`.
- The result is `-10`.

Other examples include:

```python
a = 10

print(-a)
print(+a)
print(not True)
print(~a)
```

### B. Binary Operator

An operator that operates on two operands is called a binary operator.

**Example:**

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

- `a` and `b` are two operands.
- `+` is a binary operator.
- It performs addition on both operands.

### C. Ternary Expression

A conditional expression uses three parts:

1. A condition
2. A value if the condition is true
3. A value if the condition is false

**Syntax:**

```python
value_if_true if condition else value_if_false
```

**Example:**

```python
a = 10
b = 20

result = "a is greater" if a > b else "b is greater"

print(result)
```

**Output:**

```text
b is greater
```

**Explanation:**

- `a > b` is the condition.
- `"a is greater"` is selected if the condition is true.
- `"b is greater"` is selected if the condition is false.
- Since `10 > 20` is false, the second value is selected.

**Important:** Python's conditional expression is commonly called the ternary operator, although it is an expression rather than a traditional operator symbol.

## 7. Important Points to Remember

1. Operators perform operations on values and variables.
2. Values or variables on which operators work are called operands.
3. Python provides different categories of operators for different purposes.
4. Unary operators work with one operand.
5. Binary operators work with two operands.
6. A conditional expression contains three parts.
7. The same symbol can have different roles depending on how it is used. For example, `-` can represent subtraction or unary negation.

## 8. Conclusion

Operators are essential elements of Python programming. They allow us to perform calculations, compare values, combine conditions, assign values, and perform other operations.

Understanding operators is important before learning how to use them in Python programs.
