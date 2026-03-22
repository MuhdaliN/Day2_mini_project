class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b
    
    def divide(self, a, b):
        return a / b

    def multiply(self, a, b):
        return a * b

c = Calculator()
print(c.add(5, 3))
print(c.subtract(10, 4))
print(c.multiply(4, 2))
print(c.divide(20, 5))