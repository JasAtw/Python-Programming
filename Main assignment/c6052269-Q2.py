# Import sympy and define variable x
from sympy import *
from sympy.abc import x

# Rearrange equation in the form f(x) = 0
f = sin(x**2 + 3) - exp(x) + 5*x**3 - 6*x**2 + 4

# Differentiate function 
df = diff(f,x)

# Pick starting value and repeat calculation 20 times using Newton Raphson
xn = -1.0
for i in range(0,20):
    # Substitute current value of xn into function and its derivative
    fx = f.subs(x, xn)
    dfx = df.subs(x, xn)
    xn = xn - fx / dfx
print(xn)

# Repeat method to find second solution
xn = 0.5
for i in range(0,20):
    fx = f.subs(x, xn)
    dfx = df.subs(x, xn)
    xn = xn - fx / dfx
print(xn)

# Repeat method to find third solution
xn = 2.0
for i in range(0,20):
    fx = f.subs(x, xn)
    dfx = df.subs(x, xn)
    xn = xn - fx / dfx
print(xn)

# Repeat method to find fourth solution
xn = 9.0
for i in range(0,20):
    fx = f.subs(x, xn)
    dfx = df.subs(x, xn)
    xn = xn - fx / dfx
print(xn)
