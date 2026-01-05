#Write a program to create a class with following variables and methods - 1. Private variable named privateVar that contains an integer value 2. 
# Create a private function privMeth that prints a message 3. 
# Create a function hello that prints the value of privateVar 4. Create an object for the class and call all the functions.

class Number:
    def __init__(self,privateVar):
        self.__privateVar=privateVar
    def hello(self):
        print(self.__privateVar)
a = Number(10)
a.hello()
