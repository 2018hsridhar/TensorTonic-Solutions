def gradient_descent_quadratic(a: float, b: float, c: float, x0: float, lr: float, steps: int) -> float:
    """
    Gradient = (ax + b) ( 1D ) 
    Returns the final scalar x after the requested iterations.
    """
    x = x0
    for step in range(steps):
        gradient = (2 * a * x) + b
        x_new = x - lr * gradient 
        x= x_new
    return x
