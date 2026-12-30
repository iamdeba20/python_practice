"""import sympy as sp
x,y=sp.symbols('x y')
exp=(x-2)**2 + (y-2)**2
print(exp)
print("structurual presentation")
print(sp.srepr(exp))"""

"""import sympy as sp
l=sp.Symbol('l')
a=(50-l)*l
diff=sp.diff(a,l)
solve=sp.solve(diff,l)
print(solve)
max_area=a.subs(l,solve[0])
print(max_area)"""

"""import sympy as sp
x=sp.Symbol('x')
cx=x**2+20*x+100
rx=100*x
px=rx-cx
diff=sp.diff(px,x)
critical=sp.solve(diff,x)
print(critical)
max_profit=px.subs(x,critical[0])
print(max_profit)"""

"""import sympy as sp
a=sp.Matrix([
    [2,1,1],
    [1,3,2],
    [3,1,2]
])
b=sp.Matrix([7,11,10])

if a.det()!=0:
    x=a.inv()*b
    print(x)
else:
    print("matrix is singular")"""

"""import sympy as sp
x,y,z=sp.symbols('x,y,z')
eq1=2*x+y+z-10
eq2=x+2*y+z-11
eq3=x+y+2*z-12
sol=sp.solve([eq1,eq2,eq3],[x,y,z])
print(sol)"""

import sympy as sp
x=sp.Symbol('x')
a=sp.sin(x)+2*sp.cos(x)
res=sp.integrate(a,(x,0,sp.pi))
print(res)