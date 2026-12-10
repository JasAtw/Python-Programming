import numpy as np
from sympy import *
from sympy.abc import x

# Imported the csv file from blackboard
data = np.genfromtxt("input.csv", delimiter=",")
print(data)

# Select column A and assign coefficients
a = data[:,0]
print(a)
a1 = a[0]
a2 = a[1]
a3 = a[2]
a4 = a[3]
a5 = a[4]

# Create function using the coefficients
f = a1 * cos(a2 * x + a3) + a4 * exp(-a5*x)

# Substitute 7
answer = f.subs(x, 7)
print(answer)

# Find second derivative
answer = diff(f,x,2)
print(answer)

# Integration
answer = integrate(f,[x,pi,2*sqrt(10)])
print(answer.evalf())

# Create matrix
A = data[:,1:]
print(A)

# Calculate fourth power of A
answer = np.linalg.matrix_power(A,4)
print(answer)

# Find determinant
answer = np.linalg.det(A)
print(answer)

# Find inverse
answer = np.linalg.inv(A)
print(answer)

# Find eigenvalues and eigenvectors
l, v = np.linalg.eig(A)
print(l)
print(v)



