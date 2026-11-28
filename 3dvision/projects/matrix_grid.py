"""Interpret a 2x2 matrix as transformed basis vectors and a deformed square."""
import numpy as np

def experiment(a,b,c,d):
    A=np.array([[a,b],[c,d]],dtype=float)
    unit_square=np.array([[0,0],[1,0],[1,1],[0,1]],dtype=float)
    # Each point is stored as a row, so transpose to multiply column vectors.
    moved=(A@unit_square.T).T
    print('A:\n',A,'\nBasis 1:',A[:,0],'Basis 2:',A[:,1])
    print('Square corners:\n',moved,'\nA.T @ A:\n',A.T@A)
    print('Signed area:',np.linalg.det(A),'singular values:',np.linalg.svd(A,compute_uv=False))
    if abs(np.linalg.det(A))>1e-9: print('Inverse:\n',np.linalg.inv(A))
    else: print('Singular: lost a dimension; no inverse')
    return moved

if __name__=='__main__':
    assert np.allclose(experiment(2,1,0,1),[[0,0],[2,0],[3,1],[1,1]])
    experiment(1,1,0,0)
    experiment(-1,0,0,1)
