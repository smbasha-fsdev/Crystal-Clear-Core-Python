# Scripting Style in Python

## 1. What Is Scripting Style?

**Scripting style** is a way of writing Python programs by placing executable statements directly in the main body of a script, without necessarily defining our own functions or classes.

In this style, statements are generally written one after another, and Python executes them in sequence.

## 2. Why Do We Use Scripting Style?

We use scripting style when:

1. We want to write small and simple programs.
2. We want to perform a task quickly.
3. We want to execute instructions in a sequence.
4. We want to automate simple repetitive tasks.
5. We do not need complex program organization.
6. We want to test small pieces of Python code.

## 3. How to Write a Python Program Using Scripting Style?

In scripting style:

- We write statements directly in the Python file.
- We do not need to define our own functions.
- We do not need to create classes and objects.
- Statements are generally executed from top to bottom.

### Syntax

```python
statement1
statement2
statement3
statement4
```

## 4. Example Program

### Program: Addition of Two Numbers Using Scripting Style

```python
# Taking two numbers

a = 10
b = 20

# Performing addition

result = a + b

# Displaying the result

print("Addition:", result)
```

**Output:**

```text
Addition: 30
```

## 5. Explanation of the Program

1. `a = 10` assigns the value `10` to variable `a`.
2. `b = 20` assigns the value `20` to variable `b`.
3. `result = a + b` adds both numbers and stores the result in `result`.
4. `print()` displays the addition result.

All statements are written directly in the main body of the program. We have not defined any user-defined function or class.

## 6. Another Example

### Program: Finding Whether a Number Is Even or Odd

```python
# Taking a number

num = 10

# Checking whether the number is even or odd

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")
```

**Output:**

```text
Even Number
```

## 7. Advantages of Scripting Style

1. **Simple to write:** We can write statements directly without defining functions or classes.
2. **Easy to understand:** The execution flow is straightforward for small programs.
3. **Less code:** It often requires fewer lines for simple tasks.
4. **Quick execution:** Suitable for small tasks and experiments.
5. **Useful for automation:** Helps automate simple repetitive operations.
6. **Beginner-friendly:** Helps beginners understand basic Python statements and execution flow.

## 8. Disadvantages of Scripting Style

1. **Code repetition:** Repeated statements may need to be written multiple times.
2. **Difficult maintenance:** Large scripts can become difficult to modify and maintain.
3. **Limited reusability:** Code written directly in the main body is less convenient to reuse.
4. **Poor organization for large programs:** A large number of statements can make the program difficult to understand.
5. **Difficult testing:** Individual tasks are harder to test independently when they are not organized into functions.
6. **Not suitable for complex applications:** Large applications generally benefit from functions, classes, and better code organization.

## 9. When Should We Use Scripting Style?

Scripting style is suitable for:

- Small calculations.
- Simple programs.
- Quick experiments.
- Basic file operations.
- Small automation tasks.
- Testing Python statements.

## 10. Conclusion

Scripting style is a simple way of writing Python programs by placing executable statements directly in the main body of a script.

It is useful for small programs, simple tasks, and automation. However, for larger applications, procedural or object-oriented programming can provide better code organization and reusability.
