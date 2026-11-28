// Reading recommendations; original source pages, not redistributed content.
const READING={};
(function(){
const m='https://mml-book.github.io/book/mml-book.pdf',v='https://visionbook.mit.edu/',t='https://www.cvg.cit.tum.de/teaching/online/mvg',b='https://www.ipb.uni-bonn.de/photo12-2021/index.html',l='https://www.3blue1brown.com/topics/linear-algebra';
function put(ids,links){for(let i of ids)READING[i]=links;}
put([1,2,3,4,5],[['Khan Academy — geometry foundations','https://www.khanacademy.org/math/geometry'],['MML — §3.1–3.4: norms, inner products, lengths and angles',m]]);
put([6],[['MML §2.4–2.6: vector spaces, independence, basis and rank',m],['3Blue1Brown — linear combinations, span and basis vectors',l]]);
put([7,8,9,10],[['MML §3.2–3.8: inner products and projections',m],['MIT Ch. 38 — geometry, lines and planes',v+'homogeneous_coordinates.html']]);
put([11,12,13,14,15],[['MML §2.2–2.7: matrices, linear systems and mappings; §4.1: determinant',m],['3Blue1Brown — matrix multiplication, determinant and inverse',l]]);
put([16],[['MML §3.4–3.6: orthogonality and orthonormal bases',m]]);put([17],[['MML §4.2, §4.4: eigenvectors and diagonalization',m]]);put([18],[['MML §4.5–4.6: SVD and low-rank approximation',m]]);put([19,20],[['MML Ch. 5: vector calculus, gradients and Taylor expansion',m],['3Blue1Brown — Essence of Calculus','https://www.3blue1brown.com/topics/calculus']]);
put([21,22,23,24,25,50],[['Modern Robotics Ch. 3: rigid-body motion (text and videos)','https://modernrobotics.northwestern.edu/chapters/chapter3/'],['TUM — rigid-body motion and Lie groups, lecture materials',t],['Bonn — coordinate transformations and rotations',b]]);
put([26,27,28,29,30,31,32,35],[['MIT Ch. 39: camera modeling and calibration',v+'imaging_geometry.html'],['Bonn — camera calibration and localization lectures, slides and videos',b]]);
put([33],[['MIT Ch. 38: homogeneous coordinates',v+'homogeneous_coordinates.html']]);put([34],[['MIT Ch. 41: homographies',v+'homography.html'],['Bonn — direct linear transform',b]]);
put([36,37,38,40,41,51],[['MIT Ch. 44: multiview geometry and SfM',v+'multiview.html'],['TUM — multiple-view geometry, lecture notes and videos',t]]);put([39],[['MIT Ch. 40: stereo vision',v+'3d_scene_understanding_stereo.html']]);
put([42,43,44,45,52,54],[['MML Ch. 7: continuous optimization',m],['Bonn — estimation and bundle adjustment slides/videos',b],['TUM — nonlinear optimization and bundle adjustment',t]]);
put([46,47],[['MIT Ch. 48: optical flow estimation',v+'optical_flow.html'],['Bonn — visual features and matching',b]]);put([48,49,55],[['MML Ch. 6: probability and distributions',m],['Bonn — mobile robotics and state estimation lectures','https://www.ipb.uni-bonn.de/online-training-robotics/index.html']]);
put([53],[['MIT Ch. 44: multiview geometry and SfM',v+'multiview.html'],['TUM — visual odometry and reconstruction',t]]);put([56,57,58],[['Open3D — tutorials for point clouds, registration and integration','https://www.open3d.org/docs/release/tutorial/index.html']]);put([59],[['MIT Ch. 45: radiance fields',v+'nerf.html']]);put([60],[['Event-based vision: survey and research resources','https://github.com/uzh-rpg/event-based_vision_resources']]);
})();
