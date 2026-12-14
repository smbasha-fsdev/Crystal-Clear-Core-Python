# Compound Assignment Operators in Python

## 1. What Are Compound Assignment Operators?

Compound assignment operators are used to perform an operation on a variable and assign the resulting value back to that variable.

They combine an operation with assignment in a single statement.

They are also called **Augmented Assignment Operators**.

**Example:**

```python
a = 10

a += 5

print(a)
```

**Output:**

```text
15
```

**Explanation:**

- Initially, `a` contains 10.
- `a += 5` adds 5 to the current value of `a`.
- The resulting value is assigned back to `a`.
- Therefore, `a` becomes 15.

## 2. Why Do We Need Compound Assignment Operators?

Compound assignment operators are used to:

1. Update the existing value of a variable.
2. Perform an operation and assignment in one statement.
3. Reduce repetitive code.
4. Make calculations easier to write.
5. Update counters and totals in loops.

## 3. Types of Compound Assignment Operators

Python provides the following augmented assignment operators:

| Operator | Name | Equivalent expression for a simple variable |
|---|---|---|
| `+=` | Addition assignment | `a = a + b` |
| `-=` | Subtraction assignment | `a = a - b` |
| `*=` | Multiplication assignment | `a = a * b` |
| `/=` | Division assignment | `a = a / b` |
| `//=` | Floor division assignment | `a = a // b` |
| `%=` | Modulus assignment | `a = a % b` |
| `**=` | Exponentiation assignment | `a = a ** b` |
| `&=` | Bitwise AND assignment | `a = a & b` |
| `|=` | Bitwise OR assignment | `a = a | b` |
| `^=` | Bitwise XOR assignment | `a = a ^ b` |
| `>>=` | Right shift assignment | `a = a >> b` |
| `<<=` | Left shift assignment | `a = a << b` |
| `@=` | Matrix multiplication assignment | `a = a @ b` |

**Note:** The matrix multiplication assignment operator `@=` is included for completeness. It is relevant when working with suitable matrix objects, such as those provided by numerical libraries. It is not commonly used in basic Python programs.

## 4. Addition Assignment Operator (+=)

The addition assignment operator adds a value to the existing variable and assigns the result back to that variable.

**Syntax:**

```python
variable += value
```

**Equivalent expression:**

```python
variable = variable + value
```

**Example:**

```python
a = 10

a += 5

print(a)
```

**Output:**

```text
15
```

**Explanation:**

- Initially, `a = 10`.
- `a += 5` means `a = a + 5`.
- Therefore, `a = 10 + 5`.
- The final value is 15.

## 5. Subtraction Assignment Operator (-=)

The subtraction assignment operator subtracts a value from the existing variable and assigns the result back.

**Syntax:**

```python
variable -= value
```

**Equivalent expression:**

```python
variable = variable - value
```

**Example:**

```python
a = 20

a -= 5

print(a)
```

**Output:**

```text
15
```

**Explanation:**

- Initially, `a = 20`.
- `a -= 5` means `a = a - 5`.
- Therefore, `a = 20 - 5`.
- The final value is 15.

## 6. Multiplication Assignment Operator (*=)

The multiplication assignment operator multiplies the existing variable by a value and assigns the result back.

**Syntax:**

```python
variable *= value
```

**Equivalent expression:**

```python
variable = variable * value
```

**Example:**

```python
a = 10

a *= 5

print(a)
```

**Output:**

```text
50
```

**Explanation:**

- Initially, `a = 10`.
- `a *= 5` means `a = a * 5`.
- Therefore, `a = 10 * 5`.
- The final value is 50.

## 7. Division Assignment Operator (/=)

The division assignment operator divides the existing variable by a value and assigns the result back.

**Syntax:**

```python
variable /= value
```

**Equivalent expression:**

```python
variable = variable / value
```

**Example:**

```python
a = 20

a /= 5

print(a)
```

**Output:**

```text
4.0
```

**Explanation:**

- Initially, `a = 20`.
- `a /= 5` means `a = a / 5`.
- Therefore, `a = 20 / 5`.
- The final value is `4.0`.

## 8. Floor Division Assignment Operator (//=)

The floor division assignment operator performs floor division and assigns the result back to the variable.

**Syntax:**

```python
variable //= value
```

**Equivalent expression:**

```python
variable = variable // value
```

**Example:**

```python
a = 20

a //= 3

print(a)
```

**Output:**

```text
6
```

**Explanation:**

- Initially, `a = 20`.
- `a //= 3` means `a = a // 3`.
- 20 divided by 3 gives approximately 6.6667.
- Floor division rounds down to 6.
- The final value is 6.

## 9. Modulus Assignment Operator (%=)

The modulus assignment operator finds the remainder after division and assigns it back to the variable.

**Syntax:**

```python
variable %= value
```

**Equivalent expression:**

```python
variable = variable % value
```

**Example:**

```python
a = 20

a %= 3

print(a)
```

**Output:**

```text
2
```

**Explanation:**

- Initially, `a = 20`.
- `a %= 3` means `a = a % 3`.
- 20 divided by 3 leaves a remainder of 2.
- The final value is 2.

## 10. Exponentiation Assignment Operator (**=)

The exponentiation assignment operator raises the existing variable to the power of a value and assigns the result back.

**Syntax:**

```python
variable **= value
```

**Equivalent expression:**

```python
variable = variable ** value
```

**Example:**

```python
a = 2

a **= 3

print(a)
```

**Output:**

```text
8
```

**Explanation:**

- Initially, `a = 2`.
- `a **= 3` means `a = a ** 3`.
- Therefore, `a = 2 * 2 * 2`.
- The final value is 8.

## 11. Bitwise AND Assignment Operator (&=)

The bitwise AND assignment operator performs a bitwise AND operation and assigns the result back to the variable.

**Syntax:**

```python
variable &= value
```

**Equivalent expression:**

```python
variable = variable & value
```

**Example:**

```python
a = 10

a &= 6

print(a)
```

**Output:**

```text
2
```

**Explanation:**

Binary representation:

```text
10 = 1010
 6 = 0110
-----------
  2 = 0010
```

The bitwise AND operator returns 1 when both corresponding bits are 1.

Therefore, the result is 2.

## 12. Bitwise OR Assignment Operator (|=)

The bitwise OR assignment operator performs a bitwise OR operation and assigns the result back.

**Syntax:**

```python
variable |= value
```

**Equivalent expression:**

```python
variable = variable | value
```

**Example:**

```python
a = 10

a |= 6

print(a)
```

**Output:**

```text
14
```

**Explanation:**

Binary representation:

```text
10 = 1010
 6 = 0110
-----------
 14 = 1110
```

The bitwise OR operator returns 1 when at least one corresponding bit is 1.

Therefore, the result is 14.

## 13. Bitwise XOR Assignment Operator (^=)

The bitwise XOR assignment operator performs a bitwise XOR operation and assigns the result back.

**Syntax:**

```python
variable ^= value
```

**Equivalent expression:**

```python
variable = variable ^ value
```

**Example:**

```python
a = 10

a ^= 6

print(a)
```

**Output:**

```text
12
```

**Explanation:**

Binary representation:

```text
10 = 1010
 6 = 0110
-----------
 12 = 1100
```

The bitwise XOR operator returns 1 when the corresponding bits are different.

Therefore, the result is 12.

## 14. Right Shift Assignment Operator (>>=)

The right shift assignment operator shifts the bits of a number to the right by the specified number of positions and assigns the result back.

**Syntax:**

```python
variable >>= number_of_positions
```

**Equivalent expression:**

```python
variable = variable >> number_of_positions
```

**Example:**

```python
a = 8

a >>= 1

print(a)
```

**Output:**

```text
4
```

**Explanation:**

Binary representation:

```text
8 = 1000
```

Shifting the bits one position to the right:

```text
1000 >> 1 = 0100
```

The resulting value is 4.

## 15. Left Shift Assignment Operator (<<=)

The left shift assignment operator shifts the bits of a number to the left by the specified number of positions and assigns the result back.

**Syntax:**

```python
variable <<= number_of_positions
```

**Equivalent expression:**

```python
variable = variable << number_of_positions
```

**Example:**

```python
a = 5

a <<= 1

print(a)
```

**Output:**

```text
10
```

**Explanation:**

Binary representation:

```text
5 = 0101
```

Shifting the bits one position to the left:

```text
0101 << 1 = 1010
```

The resulting value is 10.

## 16. Matrix Multiplication Assignment Operator (@=)

The matrix multiplication assignment operator performs matrix multiplication and assigns the result back to the target.

**Syntax:**

```python
variable @= value
```

**Equivalent expression:**

```python
variable = variable @ value
```

This operator is used with objects that support matrix multiplication, such as compatible NumPy arrays.

**Example:**

```python
import numpy as np

a = np.array([[1, 2]])
b = np.array([[3], [4]])

a @= b

print(a)
```

**Output:**

```text
[[11]]
```

**Explanation:**

The multiplication is:

```text
(1 × 3) + (2 × 4) = 11
```

The result is assigned back to `a`.

**Note:** NumPy must be installed to execute this example. The `@=` operator is not a beginner-level requirement, but it is part of Python's augmented assignment operator family.

## 17. Complete Program Using Arithmetic Compound Assignment Operators

**Program:**

```python
# Program: Demonstrate Arithmetic Compound Assignment Operators

a = 20

a += 5
print("Addition Assignment:", a)

a -= 5
print("Subtraction Assignment:", a)

a *= 2
print("Multiplication Assignment:", a)

a /= 2
print("Division Assignment:", a)

a //= 3
print("Floor Division Assignment:", a)

a %= 3
print("Modulus Assignment:", a)

a **= 3
print("Exponentiation Assignment:", a)
```

**Output:**

```text
Addition Assignment: 25
Subtraction Assignment: 20
Multiplication Assignment: 40
Division Assignment: 20.0
Floor Division Assignment: 6.0
Modulus Assignment: 0.0
Exponentiation Assignment: 0.0
```

**Program Explanation:**

- Initially, `a = 20`.
- `a += 5` changes `a` to 25.
- `a -= 5` changes `a` to 20.
- `a *= 2` changes `a` to 40.
- `a /= 2` changes `a` to 20.0.
- `a //= 3` changes `a` to 6.0.
- `a %= 3` changes `a` to 0.0.
- `a **= 3` keeps the value at 0.0.

Each operation updates the existing value of `a`.

## 18. Difference Between Assignment and Compound Assignment

| Assignment | Compound assignment | Meaning |
|---|---|---|
| `a = a + 5` | `a += 5` | Add 5 to `a`. |
| `a = a - 5` | `a -= 5` | Subtract 5 from `a`. |
| `a = a * 5` | `a *= 5` | Multiply `a` by 5. |
| `a = a / 5` | `a /= 5` | Divide `a` by 5. |
| `a = a // 5` | `a //= 5` | Perform floor division. |
| `a = a % 5` | `a %= 5` | Find the remainder. |
| `a = a ** 5` | `a **= 5` | Raise `a` to the power of 5. |

**Important:** Augmented assignment is not always identical to writing `a = a + b`. For mutable objects such as lists, `+=` may update the existing object in place, whereas ordinary addition may create a new object.

## 19. Important Points to Remember

1. Compound assignment operators are also called augmented assignment operators.
2. They combine an operation and assignment.
3. `+=` adds a value and updates the variable.
4. `-=` subtracts a value and updates the variable.
5. `*=` multiplies a value and updates the variable.
6. `/=` performs division and updates the variable.
7. `//=` performs floor division and updates the variable.
8. `%=` calculates the remainder and updates the variable.
9. `**=` performs exponentiation and updates the variable.
10. Bitwise compound assignment operators work with integer bitwise operations.
11. `@=` is used for supported matrix multiplication objects.
12. Division-related compound assignments can raise `ZeroDivisionError` if the right-hand operand is zero.

## 20. Conclusion

Compound assignment operators make it easier to update existing variables by combining an operation with assignment.

They are frequently used in mathematical calculations, counters, loops, and data-processing programs.
