"""
Simple calculator module for Jenkins CI demo
"""

def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b

def subtract(a: float, b: float) -> float:
    """Subtract b from a."""
    return a - b

def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b

def divide(a: float, b: float) -> float:
    """Divide a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def is_even(number: int) -> bool:
    """Check if number is even."""
    return number % 2 == 0

def fibonacci(n: int) -> int:
    """Calculate nth Fibonacci number."""
    if n <= 0:
        raise ValueError("n must be positive")
    if n <= 2:
        return 1
    a, b = 1, 1
    for _ in range(2, n):
        a, b = b, a + b
    return b

def main():
    """Demo function."""
    print("Calculator Demo:")
    print(f"2 + 3 = {add(2, 3)}")
    print(f"10 - 4 = {subtract(10, 4)}")
    print(f"3 * 5 = {multiply(3, 5)}")
    print(f"20 / 4 = {divide(20, 4)}")
    print(f"Is 7 even? {is_even(7)}")
    print(f"Fibonacci(6) = {fibonacci(6)}")

if __name__ == "__main__":
    main()
