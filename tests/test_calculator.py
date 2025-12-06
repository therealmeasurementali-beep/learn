"""
Unit tests for calculator module
"""
import pytest
from src.calculator import add, subtract, multiply, divide, is_even, fibonacci

class TestCalculator:
    """Test cases for calculator functions."""
    
    def test_add(self):
        """Test addition function."""
        assert add(2, 3) == 5
        assert add(-1, 1) == 0
        assert add(0, 0) == 0
        assert add(2.5, 3.5) == 6.0
    
    def test_subtract(self):
        """Test subtraction function."""
        assert subtract(5, 3) == 2
        assert subtract(0, 5) == -5
        assert subtract(2.5, 1.5) == 1.0
    
    def test_multiply(self):
        """Test multiplication function."""
        assert multiply(2, 3) == 6
        assert multiply(-2, 3) == -6
        assert multiply(0, 5) == 0
        assert multiply(2.5, 2) == 5.0
    
    def test_divide(self):
        """Test division function."""
        assert divide(6, 3) == 2
        assert divide(5, 2) == 2.5
        assert divide(0, 5) == 0
        
        # Test division by zero
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(5, 0)
    
    def test_is_even(self):
        """Test even number checker."""
        assert is_even(2) is True
        assert is_even(3) is False
        assert is_even(0) is True
        assert is_even(-2) is True
    
    def test_fibonacci(self):
        """Test Fibonacci sequence."""
        assert fibonacci(1) == 1
        assert fibonacci(2) == 1
        assert fibonacci(3) == 2
        assert fibonacci(6) == 8
        
        # Test invalid input
        with pytest.raises(ValueError):
            fibonacci(0)
        with pytest.raises(ValueError):
            fibonacci(-5)

def test_edge_cases():
    """Test edge cases."""
    # Large numbers
    assert add(1000000, 1000000) == 2000000
    assert multiply(1000, 1000) == 1000000

@pytest.mark.parametrize("a,b,expected", [
    (1, 1, 2),
    (0, 0, 0),
    (-1, 1, 0),
    (1.5, 2.5, 4.0),
])
def test_add_parametrized(a, b, expected):
    """Parametrized test for add function."""
    assert add(a, b) == expected

def test_performance():
    """Performance test for fibonacci."""
    import time
    start = time.time()
    result = fibonacci(20)
    end = time.time()
    assert result == 6765
    assert (end - start) < 1.0  # Should complete in less than 1 second
