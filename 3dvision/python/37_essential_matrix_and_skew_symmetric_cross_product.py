import numpy as np

# Change only this parameter and predict the output.
p = 0.2  # Baseline magnitude (m)

E=np.array([[0.,0,0],[0,0,p],[0,-p,0]])
result=np.linalg.svd(E,compute_uv=False)

print(result)

# Regression check for the default parameter (change p back first).
if p == 0.2:
    np.testing.assert_allclose(result, [0.2, 0.2, 0.0], atol=1e-8)
