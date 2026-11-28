import numpy as np

# Change only this parameter and predict the output.
p = 4.0  # Second image u

u,v,a,b=2.,3.,p,5.
result=np.array([a*u,a*v,a,b*u,b*v,b,u,v,1])

print(result)

# Regression check for the default parameter (change p back first).
if p == 4.0:
    np.testing.assert_allclose(result, [8.0, 12.0, 4.0, 10.0, 15.0, 5.0, 2.0, 3.0, 1.0], atol=1e-8)
