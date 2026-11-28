"""Normalized DLT for a planar homography, from scratch."""
import numpy as np

def normalize(x):
    center=x.mean(axis=0)
    scale=np.sqrt(2)/np.linalg.norm(x-center,axis=1).mean()
    T=np.array([[scale,0,-scale*center[0]],[0,scale,-scale*center[1]],[0,0,1]])
    return warp(T,x),T

def warp(H,x):
    h=(H@np.column_stack([x,np.ones(len(x))]).T).T
    return h[:,:2]/h[:,2:]

def fit(x,y):
    xn,T=normalize(x); yn,S=normalize(y)
    rows=[]
    for (u,v),(a,b) in zip(xn,yn):
        q=np.array([u,v,1.]); zero=np.zeros(3)
        rows.extend([np.r_[q,zero,-a*q],np.r_[zero,q,-b*q]])
    A=np.array(rows)
    assert np.linalg.matrix_rank(A)>=8
    _,_,Vt=np.linalg.svd(A,full_matrices=True)
    H=np.linalg.solve(S,Vt[-1].reshape(3,3)@T)
    return H/H[2,2]

x=np.array([[0.,0],[1,0],[1,1],[0,1],[.3,.7],[.8,.2]])
H=np.array([[2.,.2,1],[.1,1.5,2],[.1,.05,1]])
y=warp(H,x)
H_est=fit(x,y)
np.testing.assert_allclose(H_est,H,atol=1e-9)
print('Recovered H:\n',H_est)
