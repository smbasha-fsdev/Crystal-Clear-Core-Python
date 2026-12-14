# Procedural Style in Python

## 1. What Is Procedural Style?

**Procedural style** is a programming style in which a program is organized into a sequence of instructions and reusable functions (procedures) to perform specific tasks.

In this style, a large problem is divided into smaller tasks, and each task is handled by a separate function.

Python supports procedural programming through functions defined using the `def` keyword.

## 2. Why Do We Use Procedural Style?

We use procedural style when:

1. We want to divide a large program into smaller tasks.
2. We want to avoid writing the same code repeatedly.
3. We want to reuse code through functions.
4. We want to make programs easier to understand.
5. We want to make programs easier to test and debug.
6. We want to improve code organization and maintenance.

## 3. How to Write a Python Program Using Procedural Style?

In procedural style:

- We divide the program into smaller tasks.
- We define functions using the `def` keyword.
- Each function performs a specific task.
- We call functions whenever we need to execute their instructions.
- We can pass values to functions using parameters and receive results using return values.

### Syntax

```python
def function_name():
    statement1
    statement2

function_name()
```

## 4. Example Program

### Program: Addition of Two Numbers Using Procedural Style

```python
# Defining a function for addition

def addition():

    a = 10
    b = 20

    result = a + b

    print("Addition:", result)


# Calling the function

addition()
```

**Output:**

```text
Addition: 30
```

## 5. Explanation of the Program

1. `def addition():` defines a function named `addition`.
2. `a = 10` assigns the value `10` to variable `a`.
3. `b = 20` assigns the value `20` to variable `b`.
4. `result = a + b` adds both numbers and stores the result.
5. `print()` displays the addition result.
6. `addition()` calls the function and executes its statements.

Here, the addition operation is organized inside a function instead of writing all the instructions directly in the main body of the program.

## 6. Another Example

### Program: Performing Different Operations Using Separate Functions

```python
# Function for addition

def addition():

    a = 20
    b = 10

    print("Addition:", a + b)


# Function for subtraction

def subtraction():

    a = 20
    b = 10

    print("Subtraction:", a - b)


# Function for multiplication

def multiplication():

    a = 20
    b = 10

    print("Multiplication:", a * b)


# Calling the functions

addition()
subtraction()
multiplication()
```

**Output:**

```text
Addition: 30
Subtraction: 10
Multiplication: 200
```

## 7. Advantages of Procedural Style

1. **Code reusability:** We can call the same function multiple times without rewriting its code.
2. **Modularity:** A large program can be divided into smaller functions.
3. **Easy debugging:** We can identify and correct errors in individual functions.
4. **Easy maintenance:** Changes can often be made to one function without modifying the entire program.
5. **Better organization:** Each function can perform a specific task.
6. **Reduced code repetition:** Common operations can be written once and reused.
7. **Easy testing:** Individual functions can be tested separately.

## 8. Disadvantages of Procedural Style

1. **Less suitable for very large systems:** A large collection of functions can become difficult to manage.
2. **Limited data protection:** Data may be shared between functions, and procedural programming does not provide object-based encapsulation by itself.
3. **Global variable problems:** Excessive use of global variables can make programs difficult to understand and maintain.
4. **Changes can affect multiple functions:** When functions depend heavily on shared data, modifying that data may affect different parts of the program.
5. **Less natural for some real-world models:** Applications that represent complex entities and their relationships may benefit from object-oriented design.

## 9. When Should We Use Procedural Style?

Procedural style is suitable for:

- Programs divided into clear tasks.
- Mathematical calculations.
- Small and medium-sized applications.
- Data processing tasks.
- Automation scripts with reusable operations.
- Applications where functions provide sufficient organization.

## 10. Conclusion

Procedural style is a programming approach in which a program is divided into smaller functions to perform specific tasks.

It improves code organization, reusability, testing, and maintenance. It is especially useful when a program contains multiple operations that can be organized into separate functions.
