# Camera Calibration and Epipolar Geometry Using RANSAC

A computer vision project implementing camera projection matrix estimation, camera center calculation, fundamental matrix estimation, epipolar geometry, and robust feature matching using RANSAC.

An additional confidence-based adaptive RANSAC implementation achieved a **4.01× runtime speedup** and a **76.1% reduction in iterations** on the Notre Dame image pair.

## Project Overview

This project investigates the geometric relationship between different camera views and demonstrates how mathematical constraints can improve the reliability of image feature correspondences.

The core estimation algorithms were implemented using linear algebra and numerical optimization without relying on built-in fundamental matrix estimation or RANSAC estimation functions.

## Technologies Used

- Python
- NumPy
- OpenCV
- Matplotlib
- Jupyter Notebook
- Linear Algebra
- Singular Value Decomposition (SVD)

## Methodology

### 1. Camera Projection Matrix Estimation

Implemented a least-squares approach to estimate a 3 × 4 camera projection matrix from corresponding 3D world points and 2D image coordinates.

The final matrix coefficient was fixed to 1 to resolve scale ambiguity.

**Total projection residual: 0.044535**

![Camera Projection](html/images/part1_projection.png)

### 2. Camera Center Estimation

Calculated the three-dimensional camera location from the estimated projection matrix using a linear system solver.

Estimated camera center:

- X: -1.5126
- Y: -2.3517
- Z: 0.2827

![Camera Center](html/images/part1_camera_center.png)

### 3. Fundamental Matrix Estimation

Implemented the normalized eight-point algorithm to estimate the geometric relationship between two camera views.

The algorithm consists of:

1. Centering image coordinates around their mean.
2. Scaling coordinates to improve numerical conditioning.
3. Constructing the fundamental matrix linear system.
4. Solving the system using Singular Value Decomposition.
5. Enforcing the rank-2 constraint.
6. Denormalizing the estimated fundamental matrix.

### Epipolar Geometry Visualization

![Epipolar Geometry A](html/images/part2_epipolar_a.png)

![Epipolar Geometry B](html/images/part2_epipolar_b.png)

### 4. Robust Feature Matching Using RANSAC

ORB feature correspondences were filtered using a custom RANSAC implementation.

The algorithm repeatedly samples eight correspondences, estimates a candidate fundamental matrix, evaluates symmetric epipolar distances, identifies inliers, and refines the best model.

| Parameter | Configuration |
|---|---|
| Feature matching | ORB |
| Maximum iterations | 3,000 |
| Sample size | 8 correspondences |
| Inlier threshold | 1.5 pixels |
| Matrix estimation | Normalized eight-point algorithm |

## Experimental Results

| Image Pair | Original Matches | RANSAC Inliers | Inlier Rate |
|---|---:|---:|---:|
| Mount Rushmore | 1,177 | 244 | 20.73% |
| Notre Dame | 1,282 | 704 | 54.91% |
| Gaudi | 1,037 | 222 | 21.41% |
| Woodruff Dorm | 1,137 | 306 | 26.91% |

These results were recorded during separate randomized experiments. The Notre Dame result uses the updated implementation, while the other results were recorded before the final refinement change.

Inlier rates measure geometric consistency rather than independently verified matching accuracy.

## Feature Matching Visualizations

### Mount Rushmore

Original ORB correspondences:

![Mount Rushmore Original](html/images/mount_rushmore_original.png)

RANSAC-filtered correspondences:

![Mount Rushmore RANSAC](html/images/mount_rushmore_ransac.png)

### Notre Dame

Original ORB correspondences:

![Notre Dame Original](html/images/notre_dame_original.png)

RANSAC-filtered correspondences:

![Notre Dame RANSAC](html/images/notre_dame_ransac.png)

### Gaudi

![Gaudi RANSAC](html/images/gaudi_ransac.png)

### Woodruff Dorm

![Woodruff Dorm RANSAC](html/images/woodruff_ransac.png)

## Coordinate Normalization Experiment

An additional experiment investigated the effect of coordinate normalization on fundamental matrix estimation using the same 100 RANSAC-filtered Notre Dame correspondences.

| Metric | With Normalization | Without Normalization |
|---|---:|---:|
| Mean epipolar error | 0.5929 px | 0.6262 px |
| Median epipolar error | 0.5597 px | 0.5530 px |

Coordinate normalization reduced mean epipolar error by approximately 5.3%, although the median error increased slightly.

![Normalization Comparison](html/images/normalization_comparison.png)

## Algorithm Optimization: Adaptive RANSAC

Standard RANSAC uses a fixed number of iterations, potentially performing unnecessary computations after a suitable model has been identified.

A confidence-based adaptive RANSAC algorithm was implemented to dynamically estimate the required number of iterations based on the best observed inlier ratio.

The iteration estimation formula is:

`N = log(1 - p) / log(1 - w^8)`

Where:

- N is the estimated number of required iterations.
- p is the desired confidence level (0.99).
- w is the estimated inlier ratio.
- 8 is the number of sampled correspondences.

The maximum iteration limit remains 3,000.

### Standard vs. Adaptive RANSAC

Both algorithms were evaluated on the Notre Dame correspondence set using an initial random seed of 42.

| Metric | Standard RANSAC | Adaptive RANSAC |
|---|---:|---:|
| Input correspondences | 1,282 | 1,282 |
| Iterations | 3,000 | 716 |
| Execution time | 2.178 s | 0.543 s |
| Detected inliers | 704 | 704 |
| Inlier rate | 54.91% | 54.91% |
| Reported mean error | 0.6639 px | 0.6660 px |

### Optimization Results

- Iteration reduction: 76.1%
- Runtime speedup: 4.01×
- Same number of detected inliers in the recorded experiment.

![Adaptive RANSAC Comparison](html/images/adaptive_ransac_iterations.png)

The reported mean errors were calculated using different correspondence sets: 100 visualization matches for standard RANSAC and all accepted inliers for adaptive RANSAC. Therefore, these error values are not a strictly controlled accuracy comparison.

## Project Implementation

The main algorithms are implemented in `code/student_code.py`:

- `calculate_projection_matrix()`
- `calculate_camera_center()`
- `estimate_fundamental_matrix()`
- `ransac_fundamental_matrix()`

The additional `adaptive_ransac()` implementation is available in `code/proj3.ipynb`.

## Running the Project

1. Install the required dependencies:

   `pip install numpy opencv-python matplotlib notebook`

2. Obtain the original point correspondence files and image datasets separately.
3. Open `code/proj3.ipynb` using Jupyter Notebook.
4. Configure the dataset paths.
5. Execute the notebook cells in order.
6. Run the additional adaptive RANSAC experiment.

The original datasets are not included in this repository.

## Key Skills Demonstrated

- Camera calibration
- Multiple-view geometry
- Linear algebra and numerical computation
- Least-squares estimation
- Singular Value Decomposition
- Fundamental matrix estimation
- Epipolar geometry
- ORB feature matching
- Robust model estimation
- Algorithm optimization
- Experimental performance evaluation

## Limitations and Future Work

- RANSAC results may vary due to randomized sampling.
- Inlier counts do not establish ground-truth correspondence accuracy.
- Repetitive architectural patterns can produce ambiguous feature matches.
- Adaptive RANSAC performance should be evaluated across additional image pairs.
- Future improvements could include homography estimation, stereo reconstruction, and Structure from Motion.

## Project Background and Acknowledgments

Developed as part of graduate-level Computer Vision coursework at the University of Regina.

The original assignment framework was based on Aaron Bobick's CS4495 course project, with contributions from Cusuh Ham, Samarth Brahmbhatt, Henry Hu, Grady Williams, and James Hays.

## Author

Hafiz Muhammed Abdul Rehman

Master's Student — Software Systems Engineering
