import numpy as np

# Change only this parameter and predict the output.
p = 3.0  # Coefficient c2

B=np.array([[1.,1.],[0.,1.]])
result=B@np.array([2.,p])

print(result)

# Regression check for the default parameter (change p back first).
if p == 3.0:
    np.testing.assert_allclose(result, [5.0, 3.0], atol=1e-8)
