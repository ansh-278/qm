import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
l =2       #potential well of length 2
n = int(input("Enter principal quantum number"))
x,l,k= sp.symbols('x l k')
psi= sp.Function('psi')
ode = sp.Eq(sp.diff(psi(x),x,2),-k**2*psi(x))
solution = sp.dsolve(ode,psi(x))
sp.pprint(solution)
#solving the boundary conditions
rh= solution.rhs
c1, c2 = sp.symbols('c1 c2')
c1 = rh.subs({x:0,psi(0):0})
c2 = rh.subs({x:l,psi(l):0})
sp.pprint(c1)
sp.pprint(c2)
k_n = n*np.pi/l
psi_n = rh.subs({k:k_n})
sp.pprint(psi_n)