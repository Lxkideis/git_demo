class Calculator:
    def sum(self, numbers):
        for i in numbers:
            i+=i
        return i
    
    def minus(self, a, b):
        return a-b
    
    def add(self, a,b):
        return a+b
    
    def multiply(self, a, b):
        return a*b
    
if __name__ == "__main__":
    a, b = map(int, input().split())
    print(Calculator.minus(a,b))