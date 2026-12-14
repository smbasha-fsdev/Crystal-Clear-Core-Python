# Bitwise Operators in Python

## 1. What Are Bitwise Operators?

Bitwise operators are special operators used to perform operations on the individual bits of integer values.

Computers represent integer values internally using binary digits (0s and 1s). Bitwise operators work on these binary representations.

**Example:**

```python
a = 10
b = 6

print(a & b)
```

**Output:**

```text
2
```

**Explanation:**

The binary representations are:

```text
10 = 1010
 6 = 0110
```

The `&` operator performs a bitwise AND operation on corresponding bits.

```text
1010
0110
----
0010
```

The binary result `0010` represents decimal value `2`.

## 2. Why Do We Need Bitwise Operators?

Bitwise operators are used to:

1. Perform operations on individual bits.
2. Set, clear, and check specific bits.
3. Work with binary data.
4. Manage flags and permissions.
5. Perform low-level programming operations.
6. Work with hardware-related data and communication protocols.
7. Perform efficient bit manipulation.

## 3. Types of Bitwise Operators

Python provides six main bitwise operators.

| Operator | Name | Description |
|---|---|---|
| `&` | Bitwise AND | Sets a result bit to 1 when both corresponding bits are 1. |
| `|` | Bitwise OR | Sets a result bit to 1 when at least one corresponding bit is 1. |
| `^` | Bitwise XOR | Sets a result bit to 1 when corresponding bits are different. |
| `~` | Bitwise NOT | Inverts the bits of an integer. |
| `<<` | Left Shift | Shifts bits to the left. |
| `>>` | Right Shift | Shifts bits to the right. |

## 4. Binary Number System

Before learning bitwise operators, we should understand binary numbers.

The binary number system uses only two digits:

- 0
- 1

Each binary digit is called a bit.

For example:

| Decimal | Binary |
|---:|---|
| 0 | 0000 |
| 1 | 0001 |
| 2 | 0010 |
| 3 | 0011 |
| 4 | 0100 |
| 5 | 0101 |
| 6 | 0110 |
| 7 | 0111 |
| 8 | 1000 |
| 9 | 1001 |
| 10 | 1010 |

**Note:** These examples use four-bit representations for readability. Python integers are not restricted to four bits.

## 5. Bitwise AND Operator (&)

The bitwise AND operator compares corresponding bits of two integers.

It returns 1 only when both corresponding bits are 1. Otherwise, it returns 0.

**Syntax:**

```python
operand1 & operand2
```

### Truth Table

| Bit 1 | Bit 2 | Result |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

**Example:**

```python
a = 10
b = 6

result = a & b

print(result)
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

The result is 2 because only the second bit from the right is 1 in both numbers.

## 6. Bitwise OR Operator (|)

The bitwise OR operator compares corresponding bits of two integers.

It returns 1 when at least one corresponding bit is 1. It returns 0 only when both corresponding bits are 0.

**Syntax:**

```python
operand1 | operand2
```

### Truth Table

| Bit 1 | Bit 2 | Result |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 1 |

**Example:**

```python
a = 10
b = 6

result = a | b

print(result)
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

The result is 14 because at least one corresponding bit is 1 in every position.

## 7. Bitwise XOR Operator (^)

The bitwise XOR operator compares corresponding bits of two integers.

It returns 1 when the corresponding bits are different. It returns 0 when they are the same.

**Syntax:**

```python
operand1 ^ operand2
```

### Truth Table

| Bit 1 | Bit 2 | Result |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

**Example:**

```python
a = 10
b = 6

result = a ^ b

print(result)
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

The result is 12 because the first and fourth bits from the right are different.

## 8. Bitwise NOT Operator (~)

The bitwise NOT operator inverts the bits of an integer.

It changes:

- 0 into 1.
- 1 into 0.

Python integers use arbitrary precision and behave as though negative values are represented using two's complement with infinitely many sign-extension bits.

For an integer `a`, the result of `~a` is:

```python
~a = -(a + 1)
```

**Syntax:**

```python
~operand
```

**Example:**

```python
a = 10

result = ~a

print(result)
```

**Output:**

```text
-11
```

**Explanation:**

Using the mathematical rule:

```text
~10 = -(10 + 1)
    = -11
```

Therefore, the result is `-11`.

**Important:** Do not interpret the NOT operation by simply flipping a fixed four-bit representation. Python integers are not limited to four bits.

## 9. Left Shift Operator (<<)

The left shift operator shifts the bits of an integer to the left by the specified number of positions.

For non-negative integers, shifting left by `n` positions is equivalent to multiplying by \(2^n\).

**Syntax:**

```python
operand << number_of_positions
```

**Example:**

```python
a = 5

result = a << 1

print(result)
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

The binary value `1010` represents decimal value 10.

Therefore, the result is 10.

**Another Example:**

```python
a = 5

print(a << 2)
```

**Output:**

```text
20
```

Here, 5 is shifted two positions to the left, which is equivalent to multiplying it by 4.

## 10. Right Shift Operator (>>)

The right shift operator shifts the bits of an integer to the right by the specified number of positions.

For non-negative integers, shifting right by `n` positions is equivalent to floor-dividing by \(2^n\).

**Syntax:**

```python
operand >> number_of_positions
```

**Example:**

```python
a = 10

result = a >> 1

print(result)
```

**Output:**

```text
5
```

**Explanation:**

Binary representation:

```text
10 = 1010
```

Shifting the bits one position to the right:

```text
1010 >> 1 = 0101
```

The binary value `0101` represents decimal value 5.

Therefore, the result is 5.

**Another Example:**

```python
a = 20

print(a >> 2)
```

**Output:**

```text
5
```

Here, 20 is shifted two positions to the right, which is equivalent to floor-dividing it by 4.

## 11. Complete Program Using Bitwise Operators

**Program:**

```python
# Program: Demonstrate Bitwise Operators

a = 10
b = 6

print("Bitwise AND:", a & b)
print("Bitwise OR:", a | b)
print("Bitwise XOR:", a ^ b)
print("Bitwise NOT:", ~a)
print("Left Shift:", a << 1)
print("Right Shift:", a >> 1)
```

**Output:**

```text
Bitwise AND: 2
Bitwise OR: 14
Bitwise XOR: 12
Bitwise NOT: -11
Left Shift: 20
Right Shift: 5
```

**Program Explanation:**

- `a = 10` assigns 10 to variable `a`.
- `b = 6` assigns 6 to variable `b`.
- `a & b` performs bitwise AND.
- `a | b` performs bitwise OR.
- `a ^ b` performs bitwise XOR.
- `~a` performs bitwise NOT.
- `a << 1` shifts the bits one position to the left.
- `a >> 1` shifts the bits one position to the right.

## 12. Difference Between AND, OR, and XOR

Consider the following binary values:

```text
A = 1010
B = 0110
```

| Operator | Operation | Result in Binary | Decimal Result |
|---|---|---|---:|
| `&` | AND | 0010 | 2 |
| `|` | OR | 1110 | 14 |
| `^` | XOR | 1100 | 12 |

## 13. Difference Between Left Shift and Right Shift

| Left Shift (`<<`) | Right Shift (`>>`) |
|---|---|
| Shifts bits towards the left. | Shifts bits towards the right. |
| For non-negative integers, shifts left by one position like multiplication by 2. | For non-negative integers, shifts right by one position like floor division by 2. |
| Vacated right-side positions are filled with zeros. | Python uses sign extension for negative integers. |
| Example: `5 << 1` gives `10`. | Example: `10 >> 1` gives `5`. |

## 14. Important Points to Remember

1. Bitwise operators work on the bits of integer values.
2. Python provides six main bitwise operators.
3. `&` performs bitwise AND.
4. `|` performs bitwise OR.
5. `^` performs bitwise XOR.
6. `~` performs bitwise NOT.
7. `<<` performs left shift.
8. `>>` performs right shift.
9. Python integers support arbitrary precision.
10. Negative integers require understanding Python's two's-complement-style bitwise behavior.
11. Bitwise operators are different from logical operators.
12. Shift counts must be non-negative integers.

## 15. Conclusion

Bitwise operators are used to perform operations directly on the binary representation of integers.

They are especially useful in bit manipulation, low-level programming, binary data processing, flags, and other situations where individual bits need to be controlled.
