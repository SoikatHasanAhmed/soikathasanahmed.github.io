import numpy as np

# Change only this parameter and predict the output.
p = 0.2  # Best distance

d1=p
d2=.5
result=d1/d2

print(result)

# Regression check for the default parameter (change p back first).
if p == 0.2:
    np.testing.assert_allclose(result, 0.4, atol=1e-8)
