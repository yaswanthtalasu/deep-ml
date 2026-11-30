import math

def sigmoid(z: float) -> float:
    
    exp = math.exp(-z)
    result = 1 / (1+exp)
    return result