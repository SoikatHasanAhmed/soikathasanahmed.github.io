import numpy as np

# Change only this parameter and predict the output.
p = 3.9  # Voxel depth (m)

result=np.clip((4-p)/.2,-1,1)

print(result)

# Regression check for the default parameter (change p back first).
if p == 3.9:
    np.testing.assert_allclose(result, 0.5, atol=1e-8)
