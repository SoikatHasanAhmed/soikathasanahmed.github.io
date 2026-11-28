import numpy as np

# Change only this parameter and predict the output.
p = 1.0  # Candidate tx (m)

X,Z=1.,4.
observed=.5
result=((X+p)/Z-observed)**2

print(result)

# Regression check for the default parameter (change p back first).
if p == 1.0:
    np.testing.assert_allclose(result, 0, atol=1e-8)
