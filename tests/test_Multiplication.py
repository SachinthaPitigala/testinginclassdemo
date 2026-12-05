from src.main import multiply

def test_Multiply():
    assert multiply(3, 5) == 15
    assert multiply(100, 10) == 1000
    assert multiply(2, 0) == 0