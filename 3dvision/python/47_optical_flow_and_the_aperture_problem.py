import numpy as np

# Change only this parameter and predict the output.
p = 1.0  # Second gradient strength

A=np.array([[2.,0],[0,p]])
result=np.linalg.svd(A,compute_uv=False)

print(result)

# Regression check for the default parameter (change p back first).
if p == 1.0:
    np.testing.assert_allclose(result, [2.0, 1.0], atol=1e-8)
