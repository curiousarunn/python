""" ->Object oriented programming is an approch of looking at a problem using models which are organized around the real world concepts .
  -> The fundamental construct of OOP is object which combines both data structure and behaviour as a single entity

  #class is a blue print onn whaich the object is made
  class is a template defination of methods and variables in a particular kind of objext
  ->A class describes the abstract characteristics of a real life tthing
  ->there can be instance of classes and instance is an object of a class created at runtime
  ->The set of values of the attributes of a particular object is called its states
  ->The set of methods of particular object is called behaviour

  a class can consists of class and instance variable, methods, constructors etc
  #syntax

  class <class-name>:
              "docstring"
              <class suite>
 DEFINING EMPTY CLASS
 class Student(object): #()ya optional ha
        "Empty Student class"
        pass
#Creating object:
obj= Student()
print(obj) #address print kre ga   



  Features of OOP:
  1. Encapsulation: Bundling data and methods into a single unit and restricting direct to some components
  2. Abstraction : Hiding the complex implementation details and showing only the essential features to the user.
  3. Inheritance: Acquiring properties and behaviors of another class, allowing for code reuse and hierarchical relationships.
  4. Polymorphism: The ability of an object to take many forms; same method name can behave differently based on the object it is acting upon.
Encapsulation 

Public, Procted and private attributes 

name      public      this attributes can be freely used inside or outside of a class defination
_name     protected   this attriutes should not be used outside of the class defination, unless inside of a subclass defination
__name    private     this attributes can only be used inside of the class defination, not
"""