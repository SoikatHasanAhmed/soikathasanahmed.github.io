import numpy as np

# Change only this parameter and predict the output.
p = 4.0  # Endpoint x

A=np.array([1.,1.,0])
B=np.array([p,5.,0])
v=B-A
result=np.array([*v,np.linalg.norm(v)])

print(result)

# Regression check for the default parameter (change p back first).
if p == 4.0:
    np.testing.assert_allclose(result, [3.0, 4.0, 0.0, 5.0], atol=1e-8)
