# Object-Oriented Style in Python

## 1. What Is Object-Oriented Style?

**Object-oriented style (OOP)** is a programming style in which a program is organized around classes and objects.

A class is a blueprint used to create objects. An object is an instance of a class that can contain data (attributes) and behavior (methods).

Python supports object-oriented programming using classes and objects.

## 2. Why Do We Use Object-Oriented Style?

We use object-oriented style when:

1. We want to organize large programs into classes and objects.
2. We want to represent real-world entities in a program.
3. We want to combine related data and functions together.
4. We want to reuse code through inheritance.
5. We want to improve code organization and maintainability.
6. We want to develop applications with multiple related components.

## 3. Important Concepts of Object-Oriented Programming

### 1. Class

A **class** is a blueprint or template used to create objects.

It defines the attributes and methods that its objects can have.

### 2. Object

An **object** is an instance of a class.

It can contain data and use the methods defined by its class.

### 3. Attributes

**Attributes** are variables associated with a class or an object. They represent the data or properties of an object.

### 4. Methods

**Methods** are functions defined inside a class. They represent the behavior or operations that objects can perform.

## 4. How to Write a Python Program Using Object-Oriented Style?

In object-oriented style:

- We define a class using the `class` keyword.
- We create objects from the class.
- We define methods inside the class.
- We access object attributes and methods using the object.

### Syntax

```python
class ClassName:

    def method_name(self):
        statement1
        statement2


# Creating an object

obj = ClassName()

# Calling a method

obj.method_name()
```

## 5. Example Program

### Program: Addition of Two Numbers Using Object-Oriented Style

```python
# Defining a class

class Addition:

    # Defining a method

    def add(self):

        a = 10
        b = 20

        result = a + b

        print("Addition:", result)


# Creating an object

obj = Addition()

# Calling the method

obj.add()
```

**Output:**

```text
Addition: 30
```

## 6. Explanation of the Program

1. `class Addition:` creates a class named `Addition`.
2. `def add(self):` defines a method named `add` inside the class.
3. `self` refers to the current object through which the method is called.
4. `a = 10` assigns the value `10` to variable `a`.
5. `b = 20` assigns the value `20` to variable `b`.
6. `result = a + b` adds both numbers.
7. `print()` displays the addition result.
8. `obj = Addition()` creates an object of the `Addition` class.
9. `obj.add()` calls the `add()` method using the object.

Here, the addition operation is organized inside a class and its method.

## 7. Another Example

### Program: Student Details Using Object-Oriented Style

```python
# Defining a class

class Student:

    # Defining a method

    def display(self):

        name = "Basha"
        age = 26
        course = "Python"

        print("Student Name:", name)
        print("Student Age:", age)
        print("Course:", course)


# Creating an object

s = Student()

# Calling the method

s.display()
```

**Output:**

```text
Student Name: Basha
Student Age: 26
Course: Python
```

## 8. Advantages of Object-Oriented Style

1. **Code reusability:** Inheritance allows us to reuse properties and methods from existing classes.
2. **Encapsulation:** We can organize related data and methods together and control access to object data through suitable methods and conventions.
3. **Modularity:** A large application can be divided into separate classes.
4. **Easy maintenance:** Well-designed classes make programs easier to modify and maintain.
5. **Real-world representation:** Objects can represent real-world entities such as students, employees, and bank accounts.
6. **Extensibility:** New classes and features can be added without redesigning the entire application.
7. **Polymorphism:** Different objects can respond to the same method call in different ways.

## 9. Disadvantages of Object-Oriented Style

1. **More code:** Simple tasks may require additional classes and objects.
2. **Learning complexity:** Beginners need to understand classes, objects, inheritance, and other OOP concepts.
3. **Design effort:** Large applications require careful class design and planning.
4. **Overengineering:** Using classes for every small task can make a simple program unnecessarily complicated.
5. **Memory overhead:** Objects and their supporting structures can introduce additional memory usage compared with simpler approaches.

## 10. When Should We Use Object-Oriented Style?

Object-oriented style is suitable for:

- Large software applications.
- Banking applications.
- Student management systems.
- Employee management systems.
- E-commerce applications.
- Applications with multiple related entities.
- Projects that benefit from reusable and maintainable components.

## 11. Conclusion

Object-oriented style is a programming approach in which programs are organized around classes and objects.

It helps combine related data and methods, supports code reusability, and provides concepts such as inheritance, encapsulation, and polymorphism.

It is especially useful for developing large and complex applications that require good organization and maintainability.
