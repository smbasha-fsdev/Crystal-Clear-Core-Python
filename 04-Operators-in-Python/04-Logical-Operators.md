# Logical Operators in Python

## 1. What Are Logical Operators?

Logical operators are used to combine two or more conditions or to reverse the result of a condition.

They evaluate conditions and produce a Boolean result (`True` or `False`).

Python provides three logical operators:

1. `and`
2. `or`
3. `not`

**Example:**

```python
a = 10
b = 20

print(a < b and b > 15)
```

**Output:**

```text
True
```

**Explanation:**

- `a < b` evaluates to `True`.
- `b > 15` evaluates to `True`.
- The `and` operator returns `True` because both conditions are true.

## 2. Why Do We Need Logical Operators?

Logical operators are used to:

1. Combine multiple conditions.
2. Check whether all required conditions are satisfied.
3. Check whether at least one condition is satisfied.
4. Reverse a condition's logical result.
5. Implement decision-making in programs.
6. Validate multiple requirements in applications.

## 3. Types of Logical Operators

| Operator | Name | Purpose |
|---|---|---|
| `and` | Logical AND | Returns `True` when both operands are truthy. |
| `or` | Logical OR | Returns `True` when at least one operand is truthy. |
| `not` | Logical NOT | Reverses the truth value of an operand. |

## 4. Logical AND Operator (and)

The logical AND operator is used to combine two conditions.

It returns `True` only when both conditions are true.

**Syntax:**

```python
condition1 and condition2
```

### Truth Table

| Condition 1 | Condition 2 | Result |
|---|---|---|
| True | True | True |
| True | False | False |
| False | True | False |
| False | False | False |

**Example 1:**

```python
a = 10
b = 20

print(a < b and b > 15)
```

**Output:**

```text
True
```

**Explanation:**

- `a < b` means `10 < 20`, which is `True`.
- `b > 15` means `20 > 15`, which is `True`.
- Both conditions are true.
- Therefore, the result is `True`.

**Example 2:**

```python
a = 10
b = 20

print(a > b and b > 15)
```

**Output:**

```text
False
```

**Explanation:**

- `a > b` is `False`.
- `b > 15` is `True`.
- Since one condition is false, the `and` expression returns `False`.

## 5. Logical OR Operator (or)

The logical OR operator is used to combine two conditions.

It returns `True` when at least one operand is truthy. It returns `False` only when both operands are false.

**Syntax:**

```python
condition1 or condition2
```

### Truth Table

| Condition 1 | Condition 2 | Result |
|---|---|---|
| True | True | True |
| True | False | True |
| False | True | True |
| False | False | False |

**Example 1:**

```python
a = 10
b = 20

print(a < b or a > b)
```

**Output:**

```text
True
```

**Explanation:**

- `a < b` is `True`.
- `a > b` is `False`.
- At least one condition is true.
- Therefore, the result is `True`.

**Example 2:**

```python
a = 10
b = 20

print(a > b or b < a)
```

**Output:**

```text
False
```

Both conditions are false, so the result is `False`.

## 6. Logical NOT Operator (not)

The logical NOT operator is used to reverse the truth value of an expression.

- If the expression is `True`, `not` returns `False`.
- If the expression is `False`, `not` returns `True`.

**Syntax:**

```python
not condition
```

### Truth Table

| Condition | Result |
|---|---|
| True | False |
| False | True |

**Example 1:**

```python
a = 10
b = 20

print(not (a < b))
```

**Output:**

```text
False
```

**Explanation:**

- `a < b` is `True`.
- The `not` operator reverses `True` into `False`.

**Example 2:**

```python
a = 10
b = 20

print(not (a > b))
```

**Output:**

```text
True
```

**Explanation:**

- `a > b` is `False`.
- The `not` operator reverses `False` into `True`.

## 7. Complete Program Using Logical Operators

**Program:**

```python
# Program: Demonstrate Logical Operators

a = 10
b = 20

print("Logical AND:", a < b and b > 15)
print("Logical OR:", a > b or b > 15)
print("Logical NOT:", not (a < b))
```

**Output:**

```text
Logical AND: True
Logical OR: True
Logical NOT: False
```

**Program Explanation:**

- `a = 10` assigns 10 to variable `a`.
- `b = 20` assigns 20 to variable `b`.
- `a < b and b > 15` checks whether both conditions are true.
- `a > b or b > 15` checks whether at least one condition is true.
- `not (a < b)` reverses the result of the comparison.

## 8. Practical Example Using Logical Operators

**Program: Check Voting Eligibility**

```python
# Program: Check Voting Eligibility

age = 25
has_voter_id = True

if age >= 18 and has_voter_id:
    print("Eligible to vote")
else:
    print("Not eligible to vote")
```

**Output:**

```text
Eligible to vote
```

**Explanation:**

1. The age is 25.
2. The person has a voter ID.
3. The first condition `age >= 18` is true.
4. The second condition `has_voter_id` is also true.
5. Both conditions are true, so the `and` expression is true.
6. Therefore, the `if` block executes.

## 9. Important Concept: Short-Circuit Evaluation

Python uses short-circuit evaluation with logical `and` and `or` operators.

It means Python may stop evaluating an expression when the final result is already determined.

### A. Short-Circuit Evaluation with AND

In an `and` expression, if the first operand is false, Python does not need to evaluate the second operand to determine the result.

**Example:**

```python
a = 10

print(a > 20 and a / 0 > 5)
```

**Output:**

```text
False
```

**Explanation:**

- `a > 20` is false.
- The `and` expression must be false when its first operand is false.
- Therefore, Python does not evaluate `a / 0 > 5`.
- No division-by-zero error occurs.

### B. Short-Circuit Evaluation with OR

In an `or` expression, if the first operand is true, Python does not need to evaluate the second operand to determine the result.

**Example:**

```python
a = 10

print(a < 20 or a / 0 > 5)
```

**Output:**

```text
True
```

**Explanation:**

- `a < 20` is true.
- The `or` expression must be true when its first operand is true.
- Therefore, Python does not evaluate `a / 0 > 5`.
- No division-by-zero error occurs.

## 10. Important Note: Logical Operators Can Return Non-Boolean Values

In Python, `and` and `or` do not always return the Boolean values `True` or `False`.

They return one of their operands according to their truth-value evaluation.

**Example:**

```python
print(10 and 20)
print(0 and 20)

print(10 or 20)
print(0 or 20)
```

**Output:**

```text
20
0
10
20
```

**Explanation:**

- `10 and 20` returns `20` because both operands are truthy.
- `0 and 20` returns `0` because the first operand is falsy.
- `10 or 20` returns `10` because the first operand is truthy.
- `0 or 20` returns `20` because the first operand is falsy.

The `not` operator always returns a Boolean value.

## 11. Difference Between AND, OR, and NOT

| Operator | Meaning | When does it return True? |
|---|---|---|
| `and` | Logical AND | When both operands are truthy. |
| `or` | Logical OR | When at least one operand is truthy. |
| `not` | Logical NOT | When its operand is falsy. |

## 12. Important Points to Remember

1. Python provides three logical operators: `and`, `or`, and `not`.
2. Logical operators are used to combine or reverse conditions.
3. `and` requires both operands to be truthy to return a truthy result.
4. `or` returns a truthy result when at least one operand is truthy.
5. `not` reverses the truth value and always returns a Boolean.
6. Python uses short-circuit evaluation with `and` and `or`.
7. `and` and `or` can return operand values rather than only `True` or `False`.
8. Logical operators are commonly used in conditional statements and loops.

## 13. Conclusion

Logical operators are important in Python because they allow programmers to combine multiple conditions, check different requirements, and reverse logical results.

The three logical operators are `and`, `or`, and `not`.
