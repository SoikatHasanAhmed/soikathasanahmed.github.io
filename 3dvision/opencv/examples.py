"""Reproducible synthetic OpenCV demonstrations. No third-party image assets.
Run from any directory: python opencv/examples.py
"""
from pathlib import Path
import json
import numpy as np
import cv2 as cv
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets'/'outputs'; OUT.mkdir(parents=True,exist_ok=True)
rng=np.random.default_rng(7); cv.setRNGSeed(7)
K=np.array([[500.,0,320],[0,500,240],[0,0,1]])
D=np.zeros(5); z=np.zeros((3,1)); X=rng.uniform([-1,-.7,3],[1,.7,6],(40,3))
def project(X,r=z,t=z):return cv.projectPoints(X,r,t,K,D)[0].reshape(-1,2)
def save(name,img):
    assert cv.imwrite(str(OUT/(name+'.png')),img)
def canvas():return np.full((480,640,3),248,np.uint8)
def mark(img,p,color=(30,140,0),rad=4):
    for a in np.asarray(p).reshape(-1,2):cv.circle(img,tuple(np.round(a).astype(int)),rad,color,-1,cv.LINE_AA)
def scene():
    img=canvas()
    for i in range(55):
        x,y=rng.integers([25,25],[615,455]); c=tuple(int(v) for v in rng.integers(10,220,3));cv.circle(img,(x,y),int(rng.integers(4,19)),c,-1)
    for j in range(8):cv.putText(img,str(j), (50+j*65,240),cv.FONT_HERSHEY_SIMPLEX,.8,(30,30,30),2)
    return img
base=scene(); save('scene',base)
results={}
def record(k,**v):results[k]=v
# 1. Image operations
im=base; gray=cv.cvtColor(im,cv.COLOR_BGR2GRAY); blur=cv.GaussianBlur(gray,(7,7),1.4); edges=cv.Canny(blur,50,120)
save('gray',gray);save('blur',blur);save('edges',edges);record('image',shape=list(im.shape),edge_pixels=int(np.count_nonzero(edges)))
# 2. Affine and perspective transformation
M=cv.getRotationMatrix2D((320,240),25,0.85); warped=cv.warpAffine(im,M,(640,480));save('affine',warped)
a=np.float32([[0,0],[639,0],[639,479],[0,479]]); b=np.float32([[80,50],[570,20],[630,440],[30,400]])
H=cv.getPerspectiveTransform(a,b); w=cv.warpPerspective(im,H,(640,480));save('perspective',w);record('warp',affine=M.tolist(),homography=H.tolist())
# 3. Projection and rotation
rv=np.array([.12,.18,.24]); R,_=cv.Rodrigues(rv); p,j=cv.projectPoints(X,rv,z,K,D); manual=(K@(R@X.T)).T;manual=manual[:,:2]/manual[:,2:]
assert np.allclose(p.reshape(-1,2),manual);pic=canvas();mark(pic,project(X),(130,130,130));mark(pic,p,(30,140,0));save('projection',pic);record('projection',max_error=float(np.max(abs(manual-p.reshape(-1,2)))),jacobian=list(j.shape),R=R.tolist())
# 4. Lens distortion: generate physically consistent distorted checker grid using inverse mapping
u,v=np.meshgrid(np.arange(640,dtype=np.float32),np.arange(480,dtype=np.float32)); grid=canvas()
for k in range(20,640,30):cv.line(grid,(k,0),(k,479),(20,20,20),1)
for k in range(20,480,30):cv.line(grid,(0,k),(639,k),(20,20,20),1)
dist=np.array([-.25,.06,0.,0.,0.]); raw=np.dstack([u,v]).reshape(-1,1,2); ideal=cv.undistortPoints(raw,K,dist,P=K).reshape(480,640,2)
distorted=cv.remap(grid,ideal[:,:,0],ideal[:,:,1],cv.INTER_LINEAR); corrected=cv.undistort(distorted,K,dist)
save('grid',grid);save('distorted',distorted);save('undistorted',corrected);record('distortion',coefficients=dist.tolist())
# 5. Calibration: exact synthetic projected board corners, plus real detector on a rendered board
obj=np.zeros((7*5,3),np.float32);obj[:,:2]=np.mgrid[0:7,0:5].T.reshape(-1,2)*.035
board=np.zeros((6*50,8*50),np.uint8)
for yy in range(6):
 for xx in range(8):board[yy*50:(yy+1)*50,xx*50:(xx+1)*50]=255*((xx+yy)%2)
board=cv.copyMakeBorder(board,50,50,50,50,cv.BORDER_CONSTANT,value=220);found,corners=cv.findChessboardCorners(board,(7,5));assert found
show=cv.cvtColor(board,cv.COLOR_GRAY2BGR);cv.drawChessboardCorners(show,(7,5),corners,found);save('board',board);save('corners',show)
objs=[];imgs=[]
for i in range(14):
 r=rng.uniform(-.5,.5,3);t=np.array([rng.uniform(-.12,.04),rng.uniform(-.08,.03),rng.uniform(.5,1.1)]);p=project(obj.astype(float),r,t).astype(np.float32);objs.append(obj.copy());imgs.append(p.reshape(-1,1,2))
err,k,d,rr,tt=cv.calibrateCamera(objs,imgs,(640,480),None,None);assert err<.01 and np.allclose(k,K,atol=1);img=canvas();mark(img,imgs[0],(40,100,220));rp=cv.projectPoints(obj,rr[0],tt[0],k,d)[0];mark(img,rp,(20,150,20),2);save('calibration',img);record('calibration',rms=float(err),K=k.tolist(),views=len(objs))
# 6. Pose estimation
rtrue=np.array([.10,-.12,.07]); ttrue=np.array([.15,-.1,.4]); observed=project(X,rtrue,ttrue);ok,r,t=cv.solvePnP(X,observed,K,D,flags=cv.SOLVEPNP_ITERATIVE);assert ok and np.allclose(r.ravel(),rtrue,atol=1e-6) and np.allclose(t.ravel(),ttrue,atol=1e-6)
obs=observed.copy();obs[:6]+=40;ok2,r2,t2,inliers=cv.solvePnPRansac(X,obs,K,D,iterationsCount=200,reprojectionError=2.,confidence=.99);assert ok2 and len(inliers)>=33
img=canvas();mark(img,obs,(30,40,220));mark(img,project(X,r2,t2),(20,160,20),2);save('pnp',img);record('pnp',inliers=len(inliers),rvec=r.ravel().tolist(),tvec=t.ravel().tolist())
# 7. SIFT and robust homography
sift=cv.SIFT_create(nfeatures=500);k1,d1=sift.detectAndCompute(im,None);k2,d2=sift.detectAndCompute(w,None);bf=cv.BFMatcher(cv.NORM_L2);pairs=bf.knnMatch(d1,d2,k=2);good=[a for a,b in pairs if a.distance<.75*b.distance];assert len(good)>10
A=np.float32([k1[m.queryIdx].pt for m in good]);B=np.float32([k2[m.trainIdx].pt for m in good]);hh,mask=cv.findHomography(A,B,cv.RANSAC,3.);assert hh is not None
save('keypoints',cv.drawKeypoints(im,k1,None));save('matches',cv.drawMatches(im,k1,w,k2,good,None,flags=2));save('inliers',cv.drawMatches(im,k1,w,k2,good,None,matchesMask=mask.ravel().tolist(),flags=2));record('matching',keypoints=len(k1),ratio_matches=len(good),inliers=int(mask.sum()))
# 8. Two-view geometry with independent known synthetic correspondences
R2,_=cv.Rodrigues(np.array([.01,.03,-.02]));t2=np.array([-.25,0,0.]);p1=project(X);p2=project(X,np.array([.01,.03,-.02]),t2)
F,fmask=cv.findFundamentalMat(p1,p2,cv.FM_8POINT);E,emask=cv.findEssentialMat(p1,p2,K,method=cv.RANSAC,prob=.999,threshold=.5);count,rr,tt,pmask=cv.recoverPose(E,p1,p2,K,mask=emask);assert count>20
lines=cv.computeCorrespondEpilines(p1.reshape(-1,1,2),1,F).reshape(-1,3);i1=canvas();i2=canvas()
for i,(a,b,c) in enumerate(lines[:12]):
 col=tuple(int(x) for x in rng.integers(20,220,3));mark(i1,p1[i],col);mark(i2,p2[i],col);cv.line(i2,(0,int(-c/b)),(639,int(-(a*639+c)/b)),col,1,cv.LINE_AA)
save('epipolar-left',i1);save('epipolar-right',i2)
P1=K@np.eye(3,4);P2=K@np.column_stack([R2,t2]);h=cv.triangulatePoints(P1,P2,p1.T,p2.T);recon=(h[:3]/h[3]).T;assert np.allclose(recon,X,atol=1e-7);record('two-view',cheirality=int(count),triangulation_rmse=float(np.sqrt(np.mean((recon-X)**2))))
# 9. Rectified stereo (synthetic constant 16 px disparity)
left=rng.integers(0,256,(240,320),np.uint8);left=cv.GaussianBlur(left,(3,3),.4);right=np.zeros_like(left);right[:,:-16]=left[:,16:];matcher=cv.StereoSGBM_create(minDisparity=0,numDisparities=64,blockSize=5,P1=8*25,P2=32*25,uniquenessRatio=8,speckleWindowSize=50,speckleRange=1);dis=matcher.compute(left,right).astype(np.float32)/16.;valid=dis>0;median=float(np.median(dis[valid]));assert abs(median-16)<.25
vis=cv.applyColorMap(np.uint8(np.clip(dis/32,0,1)*255),cv.COLORMAP_TURBO);vis[~valid]=0;Q=np.array([[1,0,0,-160],[0,1,0,-120],[0,0,0,500],[0,0,5,0]],float);cloud=cv.reprojectImageTo3D(dis,Q);depth=cloud[:,:,2];record('stereo',median_disparity=median,median_depth=float(np.median(depth[valid])),valid_fraction=float(valid.mean()));save('stereo-left',left);save('stereo-right',right);save('disparity',vis);depthvis=cv.applyColorMap(np.uint8(np.clip(np.where(valid,depth,0)/10,0,1)*255),cv.COLORMAP_VIRIDIS);depthvis[~valid]=0;save('depth',depthvis)
# 10. Optical flow
nextim=cv.warpAffine(gray,np.float32([[1,0,8],[0,1,5]]),(640,480));p0=cv.goodFeaturesToTrack(gray,100,.02,8);pnext,st,e=cv.calcOpticalFlowPyrLK(gray,nextim,p0,None,winSize=(21,21),maxLevel=3);valid=st.ravel()==1;delta=pnext[valid]-p0[valid];assert np.allclose(np.median(delta.reshape(-1,2),axis=0),[8,5],atol=.5);pic=cv.cvtColor(nextim,cv.COLOR_GRAY2BGR)
for a,b in zip(p0[valid].reshape(-1,2),pnext[valid].reshape(-1,2)):cv.arrowedLine(pic,tuple(a.astype(int)),tuple(b.astype(int)),(0,100,230),1,tipLength=.3)
save('flow-before',gray);save('flow-after',pic);record('flow',tracked=int(valid.sum()),median_motion=np.median(delta.reshape(-1,2),axis=0).tolist())
(OUT/'results.json').write_text(json.dumps(results,indent=2));print(cv.__version__,json.dumps(results,indent=2))
