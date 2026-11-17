def estimate_derivative(function, x, h=1e-5):
    return (function(x + h) - function(x - h)) / (2 * h)

def take_square(x):
    return x ** 2

square_taker = lambda x: x**2

print(estimate_derivative(take_square, 3))
print(estimate_derivative(square_taker, 3))




def integrate_riemann(function,steps=1000):
    a = 0
    b = 1
    total_area = 0
    step_size = (b - a) / steps
    for i in range(0,steps):
        xi = (i+0.5) * step_size
        total_area += function(xi) * step_size
    return total_area


def f_x_twice(x,function):
    return function(function(x))

print(integrate_riemann(take_square))
print(f_x_twice(2,lambda x: x**2))