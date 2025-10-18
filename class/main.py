class calculation:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b
    def sub(self):
        return self.a - self.b
    def mul(self):
        return self.a * self.b
    def div(self):
        if self.b != 0:
            return self.a / self.b
        else:
            return "Division by zero is not allowed."
if __name__ == "__main__":
    x = 5
    y = 7
    calc = calculation(x, y)
    print(f"The sum of {x} and {y} is {calc.add()}")
    print(f"The difference of {x} and {y} is {calc.sub()}")
    print(f"The product of {x} and {y} is {calc.mul()}")
    print(f"The quotient of {x} and {y} is {calc.div()}")