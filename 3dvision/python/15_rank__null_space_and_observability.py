import numpy as np

# Change only this parameter and predict the output.
p = 0.0  # Third-axis sensitivity

A=np.diag([1.,1.,p])
result=np.linalg.svd(A,compute_uv=False)

print(result)

# Regression check for the default parameter (change p back first).
if p == 0.0:
    np.testing.assert_allclose(result, [1.0, 1.0, 0.0], atol=1e-8)
