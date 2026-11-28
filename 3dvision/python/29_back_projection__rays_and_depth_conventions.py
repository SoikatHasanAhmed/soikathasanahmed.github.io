import numpy as np

# Change only this parameter and predict the output.
p = 4.0  # Z-depth (m)

K=np.array([[800.,0,320],[0,800,240],[0,0,1]])
r=np.linalg.solve(K,[520,240,1])
result=p*r

print(result)

# Regression check for the default parameter (change p back first).
if p == 4.0:
    np.testing.assert_allclose(result, [1.0, 0.0, 4.0], atol=1e-8)
