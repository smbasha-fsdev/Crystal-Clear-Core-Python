# Indentation in Python

## 1. What Is Indentation?

**Indentation** refers to the spaces or tabs placed at the beginning of a line of code.

In Python, indentation is used to define a block of code and indicate which statements belong together.

Unlike languages such as Java and C#, Python uses indentation to identify code blocks instead of using curly braces `{}`.

## 2. Why Do We Use Indentation in Python?

We use indentation in Python for the following reasons:

1. To define blocks of code.
2. To identify statements that belong to a particular condition.
3. To identify statements that belong to loops.
4. To identify statements inside functions and classes.
5. To improve code readability.
6. To maintain a clear and consistent program structure.

## 3. Rules of Indentation in Python

1. Python requires indentation after statements that introduce a block, such as `if`, `else`, `for`, `while`, `def`, and `class`.
2. Statements belonging to the same block must have the same indentation level.
3. A nested block requires additional indentation.
4. Python conventionally uses four spaces for each indentation level.
5. We should avoid mixing tabs and spaces in the same block.
6. Incorrect indentation can cause an `IndentationError`.

## 4. Example 1: Correct Indentation

### Program

```python
# Program to check whether a number is positive

num = 10

if num > 0:
    print("Positive Number")
    print("Condition is true")

print("Program completed")
```

**Output:**

```text
Positive Number
Condition is true
Program completed
```

### Explanation

- `if num > 0:` checks whether the number is greater than zero.
- The two indented `print()` statements belong to the `if` block.
- Since the condition is true, both statements are executed.
- The last `print()` statement is outside the `if` block, so it executes after the conditional block.

## 5. Example 2: Incorrect Indentation

### Program

```python
num = 10

if num > 0:
print("Positive Number")
```

**Output:**

```text
IndentationError: expected an indented block after 'if' statement
```

### Explanation

The `print()` statement should be indented because it belongs to the `if` block.

Python raises an `IndentationError` when the required indentation is missing.

## 6. Example 3: Indentation in Loops

### Program

```python
# Program to print numbers from 1 to 5

for i in range(1, 6):
    print(i)

print("Loop completed")
```

**Output:**

```text
1
2
3
4
5
Loop completed
```

### Explanation

- The `print(i)` statement is indented, so it belongs to the `for` loop.
- It executes during every iteration.
- The final `print()` statement is outside the loop, so it executes after the loop finishes.

## 7. Example 4: Nested Indentation

### Program

```python
num = 10

if num > 0:
    if num % 2 == 0:
        print("Positive Even Number")
    else:
        print("Positive Odd Number")
```

**Output:**

```text
Positive Even Number
```

### Explanation

- The first `if` statement checks whether the number is positive.
- Inside that block, the second `if` checks whether the number is even.
- The nested statements use additional indentation to show their relationship.
- Since `10` is positive and even, the program prints `Positive Even Number`.

## 8. Advantages of Indentation

1. **Improves readability:** Code becomes easier to read and understand.
2. **Defines code blocks:** It clearly identifies which statements belong together.
3. **Maintains consistency:** It encourages a uniform program structure.
4. **Reduces unnecessary symbols:** Python does not require curly braces to define code blocks.
5. **Helps debugging:** A clear structure makes it easier to identify misplaced statements.

## 9. Disadvantages of Indentation

1. **Indentation errors:** Incorrect spacing can cause errors.
2. **Beginners may get confused:** New programmers may accidentally use different indentation levels.
3. **Mixing tabs and spaces:** Inconsistent use of tabs and spaces can cause problems.
4. **Editing difficulties:** Copying code from different sources may introduce inconsistent indentation.

## 10. Important Points to Remember

- Indentation means spaces or tabs at the beginning of a line.
- Python uses indentation to define code blocks.
- Four spaces per indentation level is the recommended convention.
- Statements in the same block must have consistent indentation.
- Nested blocks require additional indentation.
- Incorrect indentation may cause an `IndentationError`.
- Python uses indentation instead of curly braces for defining code blocks.

## 11. Conclusion

Indentation is an important feature of Python programming.

It defines code blocks, improves readability, and maintains a clear program structure. Therefore, programmers must use proper and consistent indentation while writing Python programs.
