from pathlib import Path
import json
p=Path(__file__).resolve().parent
source=(p/'examples.py').read_text(); results=json.loads((p.parent/'assets/outputs/results.json').read_text())
# excerpt per actual executed pipeline, includes setup through linked full script
blocks=source.split('\n# '); excerpts={}
for b in blocks:
 if b[:2].rstrip('.').isdigit() or b[:1].isdigit():
  num=int(b.split('.')[0]);excerpts[num]='# '+b.split('\n# ')[0].split('\n(OUT/')[0].strip()
metadata=[('image','Image operations',1,['scene','gray','blur','edges'],'Noise suppression before gradient thresholds.'),('warp','Affine and projective warps',2,['scene','affine','perspective'],'An affine map preserves parallel lines; a homography need not.'),('projection','Rotation and projection',3,['projection'],'Gray points: before rotation. Green points: after rotation. NumPy projection is compared to OpenCV.'),('distortion','Lens distortion and correction',4,['grid','distorted','undistorted'],'Straight ideal grid, simulated distorted grid and corrected image.'),('calibration','Checkerboard and calibration',5,['board','corners','calibration'],'Detected corners come from a rendered checkerboard. Calibration uses 14 separately simulated exact views.'),('pnp','Robust 3D-to-2D pose',6,['pnp'],'Red measurements include six deliberate outliers; green predictions use RANSAC pose.'),('matching','Feature matching and homography',7,['scene','perspective','keypoints','matches','inliers'],'SIFT descriptors, ratio test, and RANSAC filtering on a synthetic textured scene.'),('two-view','Epipolar geometry and triangulation',8,['epipolar-left','epipolar-right'],'Corresponding synthetic pixels and estimated epipolar lines; reconstruction uses known metric projection matrices.'),('stereo','Stereo disparity and depth',9,['stereo-left','stereo-right','disparity','depth'],'Synthetic 16-pixel shift; black marks invalid pixels in color maps.'),('flow','Optical flow',10,['flow-before','flow-after'],'Synthetic translation of 8 pixels right, 5 down; orange arrows are estimated tracks.')]
items=[dict(key=k,title=t,images=im,description=d,code=excerpts[n],result=results[k]) for k,t,n,im,d in metadata]
(p/'examples.js').write_text('const CVDEMOS='+json.dumps(items,ensure_ascii=False)+';')
