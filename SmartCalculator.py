import math
from datetime import datetime

class Calculator():
    def add(self):
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: ")) 
        result = a+b 
        print("Answer:",result)
        
    def subtract(self):
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: ")) 
        result = a-b 
        print("Answer:",result)
        
    def multiply(self):
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: ")) 
        result = a*b 
        print("Answer:",result)
        
    def divide(self):
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: ")) 
        result = a/b 
        print("Answer:",result)
        
    def power(self):
        base = int(input("Enter first number: "))
        exponent = int(input("Enter second number: ")) 
        result = base ** exponent 
        print("Answer:",result)
    
    def square_root(self):
        num = float(input("Enter a number: "))
        result = math.sqrt(num)
        print(f"Square Root of {num} is", result)

    def factorial(self):
        num = int(input("Enter the number:"))
        result = math.factorial(num)
        print(f"Factorial of {num} is: {result}")  
    def prime_check(self):
        num = int(input("Enter the number:"))
        if num <= 1:
            print(f"{num} is not prime")
        else:
            prime = True
            
            for i in range(2,num):
                if num % i==0:
                    prime = False
                    break
            if prime:
                print(f"{num} is a prime number")
            else:
                print(f"{num} is not a prime number")
    
    def b_m_i(self):
        height = float(input("Enter the height:"))
        weight = float(input("Enter the weight:"))
        result = weight/(height ** 2)
        print("the bmi is :",result)
    
    def c_to_f(self):
        celsius = int(input("Enter the celsius temp:"))
        fahrenheit = (celsius * 9/5) + 32
        print(f"{celsius}°C = {fahrenheit:.2f}°F")
    
    def f_to_c(self):
        fahrenheit = int(input("Enter the fahenheit temp:"))
        celsius = (fahrenheit - 32) * 5/9
        print(f"{fahrenheit}°F = {celsius:.2f}°C")
        
    def c_to_k(self):
        celsius = int(input("Enter the celsius temp:"))
        kelvin = celsius + 273.15
        print(f"{celsius}°C = {kelvin:.2f} K")
    
    def k_to_c(self):
        kelvin = int(input("Enter kelvin temp:"))
        celsius = kelvin - 273.15
        print(f"{kelvin} K = {celsius:.2f}°C")
        
    def age_calc(self):
        birth_year = int(input("Enter the birth year : "))
        current_year = datetime.now().year
        result = current_year - birth_year
        print(f"your age is {result}")
        
    def simple_interest(self):
        principal = float(input("Enter the initial money that you are invested: "))
        rate = float(input("Enter interest percentage per year:"))
        time = float(input("enter the time in(years):"))
        # Simple Interest
        simple_interest = (principal * rate * time) / 100
        print(f"simple interest = {simple_interest:.2f}")
        
    def compound_interest(self):
        principal = float(input("Enter the initial money that you are invested: "))
        rate = float(input("Enter interest percentage per year:"))
        time = float(input("enter the time in(years):"))
        amount = principal * (1 + rate / 100) ** time
        compound_interest = amount - principal
        print(f"Compound Interest = {compound_interest:.2f}")
        
    def gcd(self):
        num_1 = int(input("Enter the num_1:"))
        num_2 = int(input("Enter the num_2:"))
        result = math.gcd(num_1,num_2)
        print(f"gcd of{num_1,num_2} is {result}")
        
    def lcm(self):
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))

        gcd = math.gcd(num1, num2)
        lcm = abs(num1 * num2) // gcd
        print("LCM is:", lcm)    
        
    def modulus(self):
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        result = num1 % num2
        print(f"modulus is {result}")
            
    def floor_div(self):
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        result = num1 // num2
        print(result)
        
    def absolute(self):
        num = int(input("Enter first number: "))
        result = abs(num)
        print(f"""Absolute value means the distance of a number from zero, so it is always positive.
               Absolute of the {num} is {result}""")
        
    def percentage(self):
        obtained_marks = float(input("Enter obtained marks: "))
        total_marks = float(input("Enter total marks: "))
        percentage = (obtained_marks / total_marks) * 100
        print(f"Percentage = {percentage:.2f}%")
        
calc = Calculator()

while True:
    print("""
    1.ADDITION
    2.SUBTRACTION
    3.MULTIPLICATION
    4.DIVITION
    5.POWER or EXPONENT
    6.SQUARE ROOT
    7.FACTORIAL
    8.PRIME CHECK
    9.BMI
    10.TEMPERATURE CONVERTER
        10.1. CELSIOUS TO FAHRENHEIT
        10.2. FAHRENHEIT TO CELSIUS
        10.3. CELSIUS TO KELVIN
        10.4. KELVIN TO CELSIUS
    11.AGE CALCULATOR
    12.SIMPLE INTEREST
    13.COMPOUND INTEREST
    14.GCD
    15.LCM
    16.MODULUS
    17.FLOOR DIVISION
    18.ABSOLUTE
    19.PERCENTAGE
    20.EXIT""")
    
    choice = float(input("Enter your choice(1-20): "))
    
    if choice == 1:
        calc.add()
    elif choice == 2:
        calc.subtract()
    elif choice == 3:
        calc.multiply()
    elif choice == 4:
        calc.divide()
    elif choice == 5:
        calc.power()
    elif choice == 6:
        calc.square_root()
    elif choice == 7:
        calc.factorial()
    elif choice == 8:
        calc.prime_check()
    elif choice == 9:
        calc.b_m_i()
    elif choice == 10.1:
        calc.c_to_f()
    elif choice == 10.2:
        calc.f_to_c()
    elif choice == 10.3:
        calc.c_to_k()
    elif choice == 10.4:
        calc.k_to_c()
    elif choice == 11:
        calc.age_calc()
    elif choice == 12:
        calc.simple_interest()
    elif choice == 13:
        calc.compound_interest()
    elif choice == 14:
        calc.gcd()
    elif choice == 15:
        calc.lcm()
    elif choice == 16:
        calc.modulus()
    elif choice == 17:
        calc.floor_div()
    elif choice == 18:
        calc.absolute()
    elif choice == 19:
        calc.percentage()
    elif choice == 20:
        print("Calculator closed")
        break
    else:
        print("Invalid input")
        
        
    
    
    
