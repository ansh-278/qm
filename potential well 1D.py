import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
n = int(input("Enter principal quantum number"))
x,l,k,E,hbar,m= sp.symbols('x l k E hbar m')
psi= sp.Function('psi')
ode = sp.Eq(sp.diff(psi(x),x,2),-k**2*psi(x))
solution = sp.dsolve(ode,psi(x))
sp.pprint(solution)
k_new = sp.sqrt(2*m*E)/hbar
gen=solution.subs({k:k_new})
sp.pprint(gen)
