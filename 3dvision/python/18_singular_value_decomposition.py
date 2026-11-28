import numpy as np

# Change only this parameter and predict the output.
p = 0.2  # Small singular value

A=np.diag([4.,p])
U,s,Vt=np.linalg.svd(A)
result=s

print(result)

# Regression check for the default parameter (change p back first).
if p == 0.2:
    np.testing.assert_allclose(result, [4.0, 0.2], atol=1e-8)
