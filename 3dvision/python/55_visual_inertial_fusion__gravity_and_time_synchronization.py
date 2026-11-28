import numpy as np

# Change only this parameter and predict the output.
p = 0.1  # Uncorrected acceleration bias (m/s²)

t=5.
result=.5*p*t*t

print(result)

# Regression check for the default parameter (change p back first).
if p == 0.1:
    np.testing.assert_allclose(result, 1.25, atol=1e-8)
