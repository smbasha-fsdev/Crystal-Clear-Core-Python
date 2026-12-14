# Why Is Python an Interpreted Language?

## 1. What Is an Interpreted Language?

An **interpreted language** is a programming language in which program instructions are executed with the help of an interpreter or runtime system rather than requiring the programmer to manually compile the source code into a standalone machine-code executable.

An interpreter or runtime system helps translate and execute the program.

Examples of languages commonly described as interpreted include:

- Python
- JavaScript
- Ruby
- PHP

## 2. What Is an Interpreter?

An **interpreter** is a software program or runtime component that helps execute programs written in a programming language.

It processes the program and helps the computer perform the instructions written by the programmer.

## 3. Why Is Python Called an Interpreted Language?

Python is commonly called an interpreted language because Python programs are executed through a Python interpreter.

When we run a Python program using the standard CPython implementation, the general process is:

1. We write Python source code in a `.py` file.
2. CPython parses and compiles the source code into an internal bytecode representation.
3. The Python virtual machine executes that bytecode.
4. The program produces the required output.

**Important:** Python does not simply execute every source-code line directly without compilation. CPython normally compiles source code into bytecode before executing it. This compilation is generally handled automatically.

## 4. Example of Python Program Execution

### Python Program

```python
# Program to add two numbers

a = 10
b = 20

result = a + b

print(result)
```

**Output:**

```text
30
```

### Execution Process

```text
Python Source Code (.py)
          |
          v
       Parser
          |
          v
  Bytecode Compilation
          |
          v
 Python Virtual Machine
          |
          v
       Output
```

### Explanation

- First, we write the Python program in a `.py` file.
- The Python interpreter processes the source code.
- In CPython, the source code is compiled into bytecode.
- The Python virtual machine executes the bytecode.
- Finally, the program displays the output.

## 5. Advantages of Interpreted Languages

1. **Easy execution:** Programs can generally be executed without manually creating a standalone executable.
2. **Platform flexibility:** The same source code can run on different operating systems when a compatible interpreter or runtime is available.
3. **Easy testing:** We can test and execute programs quickly during development.
4. **Interactive execution:** Python provides an interactive shell where we can execute statements and see results immediately.
5. **Simpler development workflow:** Programmers do not usually need to manage a separate compilation step themselves.

## 6. Disadvantages of Interpreted Languages

1. **Execution overhead:** Some interpreted implementations may execute programs more slowly than optimized native machine-code programs.
2. **Runtime dependency:** A compatible interpreter or runtime is generally required to execute the program.
3. **Runtime errors:** Some errors are detected only when the relevant code is executed.
4. **Distribution considerations:** Sharing a program may require providing or installing the appropriate runtime environment.

## 7. Conclusion

Python is commonly classified as an interpreted language because its programs are executed through a Python interpreter or runtime system.

In the standard CPython implementation, Python source code is first compiled into bytecode, which is then executed by the Python virtual machine.
