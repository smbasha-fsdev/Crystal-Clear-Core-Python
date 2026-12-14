# Relational (Comparison) Operators in Python

## 1. What Are Relational Operators?

Relational operators, also called comparison operators, are used to compare two values or expressions.

They compare the operands and return a Boolean result:

- `True` if the comparison is satisfied.
- `False` if the comparison is not satisfied.

**Example:**

```python
a = 10
b = 20

print(a < b)
```

**Output:**

```text
True
```

**Explanation:**

- `a` contains 10.
- `b` contains 20.
- The `<` operator checks whether `a` is less than `b`.
- Since 10 is less than 20, the result is `True`.

## 2. Why Do We Need Relational Operators?

Relational operators are used to:

1. Compare two numbers.
2. Check whether two values are equal or not equal.
3. Find the greater or smaller value.
4. Check conditions in decision-making statements.
5. Control the execution of loops.
6. Validate user input and application data.

## 3. Types of Relational Operators

Python provides six comparison operators.

| Operator | Name | Description |
|---|---|---|
| `==` | Equal to | Checks whether two values are equal. |
| `!=` | Not equal to | Checks whether two values are not equal. |
| `>` | Greater than | Checks whether the left value is greater than the right value. |
| `<` | Less than | Checks whether the left value is less than the right value. |
| `>=` | Greater than or equal to | Checks whether the left value is greater than or equal to the right value. |
| `<=` | Less than or equal to | Checks whether the left value is less than or equal to the right value. |

## 4. Equal To Operator (==)

The equal to operator is used to check whether two values are equal.

**Syntax:**

```python
operand1 == operand2
```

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

- `a` contains 10.
- `b` contains 10.
- The `==` operator compares both values.
- Since both values are equal, the result is `True`.

**Another Example:**

```python
a = 10
b = 20

print(a == b)
```

**Output:**

```text
False
```

Since 10 and 20 are not equal, the result is `False`.

## 5. Not Equal To Operator (!=)

The not equal to operator checks whether two values are different.

**Syntax:**

```python
operand1 != operand2
```

**Example:**

```python
a = 10
b = 20

print(a != b)
```

**Output:**

```text
True
```

**Explanation:**

- `a` contains 10.
- `b` contains 20.
- The `!=` operator checks whether both values are different.
- Since they are different, the result is `True`.

## 6. Greater Than Operator (>)

The greater than operator checks whether the left operand is greater than the right operand.

**Syntax:**

```python
operand1 > operand2
```

**Example:**

```python
a = 30
b = 20

print(a > b)
```

**Output:**

```text
True
```

**Explanation:**

- `a` contains 30.
- `b` contains 20.
- The `>` operator checks whether 30 is greater than 20.
- Since the condition is satisfied, the result is `True`.

## 7. Less Than Operator (<)

The less than operator checks whether the left operand is smaller than the right operand.

**Syntax:**

```python
operand1 < operand2
```

**Example:**

```python
a = 10
b = 20

print(a < b)
```

**Output:**

```text
True
```

**Explanation:**

- `a` contains 10.
- `b` contains 20.
- The `<` operator checks whether 10 is less than 20.
- Since the condition is satisfied, the result is `True`.

## 8. Greater Than or Equal To Operator (>=)

The greater than or equal to operator checks whether the left operand is greater than or equal to the right operand.

**Syntax:**

```python
operand1 >= operand2
```

**Example 1:**

```python
a = 30
b = 20

print(a >= b)
```

**Output:**

```text
True
```

30 is greater than 20, so the result is `True`.

**Example 2:**

```python
a = 20
b = 20

print(a >= b)
```

**Output:**

```text
True
```

Both values are equal, so the result is also `True`.

## 9. Less Than or Equal To Operator (<=)

The less than or equal to operator checks whether the left operand is smaller than or equal to the right operand.

**Syntax:**

```python
operand1 <= operand2
```

**Example 1:**

```python
a = 10
b = 20

print(a <= b)
```

**Output:**

```text
True
```

10 is less than 20, so the result is `True`.

**Example 2:**

```python
a = 20
b = 20

print(a <= b)
```

**Output:**

```text
True
```

Both values are equal, so the result is also `True`.

## 10. Complete Program Using Relational Operators

**Program:**

```python
# Program: Demonstrate Relational Operators

a = 10
b = 20

print("Equal to:", a == b)
print("Not equal to:", a != b)
print("Greater than:", a > b)
print("Less than:", a < b)
print("Greater than or equal to:", a >= b)
print("Less than or equal to:", a <= b)
```

**Output:**

```text
Equal to: False
Not equal to: True
Greater than: False
Less than: True
Greater than or equal to: False
Less than or equal to: True
```

## 11. Difference Between Assignment (=) and Equal To (==)

These two operators look similar, but they perform different operations.

| Operator | Name | Purpose |
|---|---|---|
| `=` | Assignment operator | Assigns a value to a variable. |
| `==` | Equal to operator | Compares two values for equality. |

**Example of Assignment (=):**

```python
a = 10

print(a)
```

**Output:**

```text
10
```

Here, `=` assigns the value 10 to variable `a`.

**Example of Equal To (==):**

```python
a = 10
b = 10

print(a == b)
```

**Output:**

```text
True
```

Here, `==` checks whether both values are equal.

## 12. Using Relational Operators in Decision-Making

Relational operators are commonly used with `if` statements.

**Example:**

```python
age = 20

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")
```

**Output:**

```text
Eligible to vote
```

**Explanation:**

1. The variable `age` contains 20.
2. The condition `age >= 18` is evaluated.
3. Since 20 is greater than or equal to 18, the condition returns `True`.
4. Therefore, the `if` block executes.

## 13. Important Points to Remember

1. Relational operators are also called comparison operators.
2. Python provides six comparison operators.
3. Comparison operators generally return Boolean values (`True` or `False`).
4. `==` checks equality, whereas `=` performs assignment.
5. `!=` checks whether two values are different.
6. Comparison operators are frequently used in `if`, `elif`, and `while` statements.
7. Python supports chained comparisons, such as `10 < a < 20`.
8. Comparing values of incompatible types may raise a `TypeError`.

## 14. Conclusion

Relational operators are used to compare values and determine whether a particular condition is true or false.

They play an important role in decision-making, conditional statements, loops, and validation in Python programming.
