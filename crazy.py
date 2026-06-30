def f(x):
    return x**2
def derivative(x, h=0.00001):
    return (f(x + h)- f(x))/h
print(f"Approximated derivative at x=5: {derivative(5)}")