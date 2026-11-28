import numpy as np

# Change only this parameter and predict the output.
p = 2.0  # Candidate slope

x=np.array([0.,1,2])
y=np.array([1.,3,5])
r=p*x+1-y
result=r@r

print(result)

# Regression check for the default parameter (change p back first).
if p == 2.0:
    np.testing.assert_allclose(result, 0, atol=1e-8)
