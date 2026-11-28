import numpy as np

# Change only this parameter and predict the output.
p = 0.2  # Radial k1

x,y=.5,.3
r2=x*x+y*y
result=np.array([x,y])*(1+p*r2)

print(result)

# Regression check for the default parameter (change p back first).
if p == 0.2:
    np.testing.assert_allclose(result, [0.534, 0.3204], atol=1e-8)
