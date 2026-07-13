def add(a,b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        return None
    return a + b

def subtract(a,b):
    return a - b