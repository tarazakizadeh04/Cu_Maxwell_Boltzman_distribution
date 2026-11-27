# Maxwell-Boltzmann Distribution for Cu at 300 K

A Python script plotting the classical Maxwell-Boltzmann energy distribution for conduction electrons in Copper ($\mathrm{Cu}$) at $T = 300\ \mathrm{K}$ under the Drude free-electron picture.

## Model & Formulation

Using the dimensionless kinetic energy variable

$$x = \frac{\frac{1}{2}m_e v^2}{k_B T}$$

the distribution function is evaluated as

$$f(x) = n_{\mathrm{Cu}} \frac{2}{\sqrt{\pi}} \sqrt{x}\, e^{-x}$$

with free electron number density $n_{\mathrm{Cu}} = 8.49 \times 10^{28}\ \mathrm{m^{-3}}$ and $T = 300\ \mathrm{K}$.


