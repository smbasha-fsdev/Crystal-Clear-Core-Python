# Arithmetic Operators in Python

## 1. What Are Arithmetic Operators?

Arithmetic operators are special symbols used to perform mathematical calculations such as addition, subtraction, multiplication, division, and finding remainders.

These operators work with numeric values such as integers and floating-point numbers.

## 2. Why Do We Need Arithmetic Operators?

We use arithmetic operators to:

1. Add two or more numbers.
2. Subtract one number from another.
3. Multiply numbers.
4. Divide numbers.
5. Find the quotient and remainder.
6. Calculate powers of numbers.
7. Perform mathematical calculations in real-world applications.

## 3. Types of Arithmetic Operators

Python provides seven commonly used arithmetic operators.

| Operator | Name | Description |
|---|---|---|
| `+` | Addition | Adds two operands. |
| `-` | Subtraction | Subtracts the second operand from the first. |
| `*` | Multiplication | Multiplies two operands. |
| `/` | Division | Performs division and returns a floating-point result. |
| `//` | Floor Division | Returns the quotient rounded down to the nearest integer value. |
| `%` | Modulus | Returns the remainder after division. |
| `**` | Exponentiation | Raises the first operand to the power of the second operand. |

## 4. Addition Operator (+)

The addition operator is used to add two or more numeric values.

**Syntax:**

```python
operand1 + operand2
```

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

- `a` contains 10.
- `b` contains 20.
- The `+` operator adds both values.
- The result is 30.

## 5. Subtraction Operator (-)

The subtraction operator is used to subtract the second operand from the first operand.

**Syntax:**

```python
operand1 - operand2
```

**Example:**

```python
a = 30
b = 10

result = a - b

print(result)
```

**Output:**

```text
20
```

**Explanation:**

- `a` contains 30.
- `b` contains 10.
- The `-` operator subtracts 10 from 30.
- The result is 20.

## 6. Multiplication Operator (*)

The multiplication operator is used to multiply two or more numeric values.

**Syntax:**

```python
operand1 * operand2
```

**Example:**

```python
a = 10
b = 5

result = a * b

print(result)
```

**Output:**

```text
50
```

**Explanation:**

- `a` contains 10.
- `b` contains 5.
- The `*` operator multiplies both values.
- The result is 50.

## 7. Division Operator (/)

The division operator is used to divide the first operand by the second operand.

It returns a floating-point result, even when the division produces a whole number.

**Syntax:**

```python
operand1 / operand2
```

**Example:**

```python
a = 20
b = 5

result = a / b

print(result)
```

**Output:**

```text
4.0
```

**Explanation:**

- `a` contains 20.
- `b` contains 5.
- The `/` operator divides 20 by 5.
- The result is `4.0`, a floating-point value.

**Important:** Division by zero raises a `ZeroDivisionError`.

## 8. Floor Division Operator (//)

The floor division operator divides the first operand by the second operand and returns the quotient rounded down to the nearest integer value.

For floating-point operands, the result can also be a floating-point value.

**Syntax:**

```python
operand1 // operand2
```

**Example 1:**

```python
a = 20
b = 3

result = a // b

print(result)
```

**Output:**

```text
6
```

**Explanation:**

- 20 divided by 3 gives approximately 6.6667.
- The `//` operator rounds the result down to the nearest integer.
- Therefore, the result is 6.

**Example 2:**

```python
a = 20.0
b = 3.0

result = a // b

print(result)
```

**Output:**

```text
6.0
```

**Important:** Floor division means rounding down towards negative infinity, not simply removing the decimal portion.

**Example 3:**

```python
print(7 // 2)
print(-7 // 2)
```

**Output:**

```text
3
-4
```

Explanation:

- `7 // 2` gives 3.5, which is rounded down to 3.
- `-7 // 2` gives -3.5, which is rounded down to -4.

## 9. Modulus Operator (%)

The modulus operator is used to find the remainder after dividing one number by another.

**Syntax:**

```python
operand1 % operand2
```

**Example:**

```python
a = 20
b = 3

result = a % b

print(result)
```

**Output:**

```text
2
```

**Explanation:**

- 20 divided by 3 gives a quotient of 6 and a remainder of 2.
- The `%` operator returns the remainder.
- Therefore, the result is 2.

**Example 2: Checking an Even or Odd Number**

```python
num = 10

result = num % 2

print(result)
```

**Output:**

```text
0
```

If a number is divisible by 2, its remainder is 0, so it is even. Otherwise, it is odd.

**Important:** In Python, the remainder generally has the same sign as the divisor.

```python
print(7 % 3)
print(-7 % 3)
print(7 % -3)
```

**Output:**

```text
1
2
-2
```

## 10. Exponentiation Operator (**)

The exponentiation operator is used to raise one number to the power of another number.

**Syntax:**

```python
operand1 ** operand2
```

**Example 1:**

```python
a = 2
b = 3

result = a ** b

print(result)
```

**Output:**

```text
8
```

**Explanation:**

- `a` contains 2.
- `b` contains 3.
- The `**` operator calculates 2 raised to the power of 3.
- \(2 \times 2 \times 2 = 8\).

**Example 2:**

```python
print(5 ** 2)
print(3 ** 3)
print(10 ** 2)
```

**Output:**

```text
25
27
100
```

## 11. Complete Program Using Arithmetic Operators

**Program:**

```python
# Program: Demonstrate Arithmetic Operators

a = 20
b = 6

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)
```

**Output:**

```text
Addition: 26
Subtraction: 14
Multiplication: 120
Division: 3.3333333333333335
Floor Division: 3
Modulus: 2
Exponentiation: 64000000
```

**Program Explanation:**

- `a = 20` assigns 20 to variable `a`.
- `b = 6` assigns 6 to variable `b`.
- `a + b` adds both numbers.
- `a - b` subtracts the second number from the first.
- `a * b` multiplies both numbers.
- `a / b` performs normal division.
- `a // b` performs floor division.
- `a % b` returns the remainder.
- `a ** b` calculates 20 raised to the power of 6.

## 12. Difference Between Division, Floor Division, and Modulus

Consider the following values:

```python
a = 20
b = 6
```

| Operator | Expression | Result | Purpose |
|---|---|---:|---|
| `/` | `20 / 6` | `3.3333...` | Returns the division result. |
| `//` | `20 // 6` | `3` | Returns the floor of the quotient. |
| `%` | `20 % 6` | `2` | Returns the remainder. |

## 13. Operator Precedence

When an expression contains multiple arithmetic operators, Python follows operator precedence to determine which operation is performed first.

For example:

```python
result = 10 + 5 * 2

print(result)
```

**Output:**

```text
20
```

**Explanation:**

1. Multiplication is performed first: `5 * 2 = 10`.
2. Addition is performed next: `10 + 10 = 20`.

Parentheses can be used to change the order of evaluation.

```python
result = (10 + 5) * 2

print(result)
```

**Output:**

```text
30
```

## 14. Important Points to Remember

1. Python provides seven commonly used arithmetic operators.
2. The `/` operator returns a floating-point result.
3. The `//` operator performs floor division.
4. The `%` operator returns the remainder.
5. The `**` operator performs exponentiation.
6. Division and floor division by zero raise `ZeroDivisionError`.
7. Parentheses can be used to control the order of operations.
8. Floor division rounds down towards negative infinity.

## 15. Conclusion

Arithmetic operators are used to perform mathematical calculations in Python programs.

They are essential for solving mathematical problems, processing numerical data, and developing real-world applications.
