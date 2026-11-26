# """
# Project name: Maxwell-Boltzman distribution for Cu
# Temperature: 300 K 
# Tara Zakizadeh 
# AUT-Nov 27
# """
#import math
import numpy as np 
import matplotlib.pyplot as plt 

m_e=9.019e-31#Kg  # electron mass
K_B= 1.380649e-23#J/K #Boltzman constant
T=300 #K #temperature
"""
# n = (rho * N_A) / M
# rho = 8960 kg/m^3, N_A = 6.022e23 mol^-1, M = 0.063546 kg/mol (1 electron/atom)
# n_Cu = (8960 * 6.022e23) / 0.063546 ≈ 8.49e28 m^-3
"""
n_Cu=8.49e28
x = np.linspace(0, 6, 500)  #x=(0.5*m_e*v**2)/(K_B*T)
#f_x = n * (2 / sqrt(pi)) * x^(1/2) * exp(-x)
f_x = n_Cu * (2.0 / np.sqrt(np.pi)) * np.sqrt(x) * np.exp(-x)

plt.plot(x,f_x)
plt.xlabel(r"$x=\frac{\frac{1}{2}mv^2}{K_B T}$")
plt.ylabel(r"$f(x)$")
plt.xlim(left=0, right=6)
plt.ylim(bottom=0, top= 4.5e28)
plt.title("Maxwell-Boltzman distribution for Cu at 300K")
plt.show()