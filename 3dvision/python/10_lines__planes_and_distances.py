import numpy as np

# Change only this parameter and predict the output.
p = 5.0  # Plane depth (m)

A=np.zeros(3)
v=np.array([1.,0,1])
n=np.array([0.,0,1])
lam=(p-n@A)/(n@v)
result=A+lam*v

print(result)

# Regression check for the default parameter (change p back first).
if p == 5.0:
    np.testing.assert_allclose(result, [5.0, 0.0, 5.0], atol=1e-8)
