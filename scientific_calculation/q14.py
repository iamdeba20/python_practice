import sympy as sp

x ,y= sp.symbols('x y')
f = x**2 + 3*y + 2
y1=3*x
f_subs=f.subs(y,y1)
sol = sp.solve(f, x)
print("solution =", sol)
