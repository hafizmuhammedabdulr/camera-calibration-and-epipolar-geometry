
#############################################################
# README.txt                                                #
#                                                           #
# ENSE 812 - Assignment A03                                #
# Camera Calibration and Fundamental Matrix Estimation      #
# with RANSAC                                               #
#                                                           #
# Student: Hafiz Muhammad Abdul Rehman                      #
# University of Regina                                      #
#############################################################

1. PROJECT OVERVIEW
-------------------------------------------------------------

This assignment implements camera calibration, fundamental
matrix estimation, and robust feature matching using RANSAC.

The project consists of three main parts:

Part I:
Camera projection matrix estimation and camera center
calculation.

Part II:
Fundamental matrix estimation using the normalized
eight-point algorithm.

Part III:
Fundamental matrix estimation using RANSAC with unreliable
ORB feature correspondences.

Additional experiments investigate coordinate normalization
and adaptive RANSAC.


2. REQUIRED IMPLEMENTATIONS
-------------------------------------------------------------

The following functions were implemented in student_code.py:

calculate_projection_matrix()

- Constructs a linear system from corresponding 3D and 2D
  points.
- Solves for the projection matrix using least squares.
- Returns a 3x4 projection matrix.

calculate_camera_center()

- Computes the camera center using the projection matrix.
- Uses NumPy's linear system solver.

estimate_fundamental_matrix()

- Normalizes image coordinates.
- Constructs the fundamental matrix equations.
- Uses SVD to estimate the matrix.
- Enforces the rank-2 constraint.
- Denormalizes the resulting matrix.

ransac_fundamental_matrix()

- Randomly samples eight point correspondences.
- Estimates a fundamental matrix for each sample.
- Calculates symmetric epipolar distances.
- Identifies inliers using a 1.5-pixel threshold.
- Retains the model with the largest inlier consensus.
- Refines the fundamental matrix using detected inliers.
- Returns up to 100 matching correspondences for display.

The algorithms were implemented without using built-in
fundamental matrix estimation or RANSAC estimation functions.


3. HOW TO RUN THE PROJECT
-------------------------------------------------------------

The project was developed and tested using Anaconda,
Python, NumPy, OpenCV, and Matplotlib.

On Windows, open Anaconda Prompt.

Navigate to the project directory:

cd C:\Users\hafiz\OneDrive\Desktop\proj3

Activate the Conda environment:

conda activate ense812

Start Jupyter Notebook:

jupyter notebook ./code/proj3.ipynb

Run the notebook cells in order.

The notebook loads the supplied point correspondence
datasets, estimates the required matrices, and generates
the corresponding visualizations.

For Part III, select an image pair in the image-loading
cell and run the ORB matching and RANSAC cells.

The notebook includes:
- Mount Rushmore
- Notre Dame
- Episcopal Gaudi
- Woodruff Dorm


4. EXPERIMENTAL RESULTS
-------------------------------------------------------------

Part I:

Total projection residual: 0.044535

Estimated camera center:
(-1.5126, -2.3517, 0.2827)

Part III recorded RANSAC results:

Mount Rushmore:
Total matches: 1177
Inliers: 244
Inlier percentage: 20.73%

Notre Dame:
Total matches: 1282
Inliers: 704
Inlier percentage: 54.91%

Gaudi:
Total matches: 1037
Inliers: 222
Inlier percentage: 21.41%

Woodruff Dorm:
Total matches: 1137
Inliers: 306
Inlier percentage: 26.91%

Note:
The results were obtained during separate randomized
RANSAC experiments. The Notre Dame result is from the
updated implementation, while the other listed image-pair
results were recorded before the final refinement change.

Results may vary slightly across runs.


5. COORDINATE NORMALIZATION EXPERIMENT
-------------------------------------------------------------

A comparison was performed between fundamental matrix
estimation with and without coordinate normalization.

The experiment used 100 RANSAC-filtered Notre Dame
correspondences for both methods.

With normalization:
Mean error: 0.5929 pixels
Median error: 0.5597 pixels

Without normalization:
Mean error: 0.6262 pixels
Median error: 0.5530 pixels

Coordinate normalization reduced the mean epipolar
error by approximately 5.3% for this experiment.

However, the median error was slightly higher with
normalization.

The comparison plot is saved as:

html/images/normalization_comparison.png

The normalization comparison demonstrates the numerical
benefit of coordinate normalization for this tested case.


6. EXTRA CREDIT: ADAPTIVE RANSAC
-------------------------------------------------------------

Extra Credit Title:
Confidence-Based Adaptive RANSAC for Fundamental
Matrix Estimation

Motivation:

Standard RANSAC uses a fixed 3000 iterations.

This can result in unnecessary computation when a good
fundamental matrix is found before all iterations are
completed.

Adaptive RANSAC was implemented to estimate the required
number of iterations dynamically based on the current
best inlier ratio.

Algorithm:

The adaptive algorithm repeatedly samples eight
correspondences and estimates a candidate fundamental
matrix using the normalized eight-point algorithm.

For every candidate model, all feature correspondences
are evaluated using symmetric epipolar distance.

When a larger consensus set is found, the algorithm
updates the required iteration count using:

N = log(1 - p) / log(1 - w^8)

where:

p = 0.99 (desired confidence)
w = estimated inlier ratio
8 = sample size

The algorithm has a maximum limit of 3000 iterations.

The final model is refined using the selected inliers.

Implementation Location:

The adaptive_ransac() function was implemented in
additional Jupyter notebook cells.

It is separate from the required
ransac_fundamental_matrix() function.

To run the extra credit:

1. Open code/proj3.ipynb.
2. Execute the notebook setup and imports.
3. Select the Notre Dame image pair in Part III.
4. Run the ORB feature extraction and matching cells.
5. Execute the additional adaptive_ransac() definition
   cell.
6. Execute the standard-versus-adaptive comparison cell.

The experiment prints the iteration count, execution
time, inlier count, and mean epipolar error.

It also generates an iteration comparison graph.


7. EXTRA CREDIT EXPERIMENTAL RESULTS
-------------------------------------------------------------

Image pair:
Notre Dame

Total correspondences:
1282

Random seed:
42

Standard RANSAC:

Iterations: 3000
Execution time: 2.178 seconds
Detected inliers: 704
Inlier rate: 54.91%
Reported mean error: 0.6639 pixels

Adaptive RANSAC:

Iterations: 716
Execution time: 0.543 seconds
Detected inliers: 704
Inlier rate: 54.91%
Reported mean error: 0.6660 pixels

Observed improvement:

Iteration reduction: approximately 76.1%
Runtime speedup: approximately 4.01 times

Both implementations detected 704 inliers in the
recorded comparison.

The standard mean error was measured on 100 visualization
correspondences, while the adaptive error was measured on
all accepted inliers. Therefore, the reported errors
should not be interpreted as a fully controlled accuracy
comparison.

The results show that adaptive stopping reduced runtime
while preserving a similar consensus result for Notre Dame.

Results may differ across other image pairs or random
seeds.

The experiment figure is:

html/images/adaptive_ransac_iterations.png


8. BELLS AND WHISTLES
-------------------------------------------------------------

Additional evaluation and visualization features include:

- Printing RANSAC inlier and outlier statistics.
- Reporting inlier percentages.
- Calculating mean, median, and maximum epipolar errors.
- Testing four different image pairs.
- Comparing normalized and unnormalized fundamental
  matrix estimation.
- Comparing fixed-iteration and adaptive RANSAC.
- Saving result images for the HTML report.

These features help explain and evaluate the implemented
methods.


9. PROJECT FILE STRUCTURE
-------------------------------------------------------------

proj3/
    README.txt
    code/
        proj3.ipynb
        student_code.py
        ...
    data/
        ...
    html/
        index.html
        images/
            part1_projection.png
            part1_camera_center.png
            part2_epipolar_a.png
            part2_epipolar_b.png
            mount_rushmore_original.png
            mount_rushmore_ransac.png
            mount_rushmore_epipolar_a.png
            mount_rushmore_epipolar_b.png
            notre_dame_original.png
            notre_dame_ransac.png
            notre_dame_epipolar_a.png
            notre_dame_epipolar_b.png
            gaudi_original.png
            gaudi_ransac.png
            gaudi_epipolar_a.png
            gaudi_epipolar_b.png
            woodruff_original.png
            woodruff_ransac.png
            woodruff_epipolar_a.png
            woodruff_epipolar_b.png
            normalization_comparison.png
            adaptive_ransac_iterations.png
    zip_submission.py

Image files are stored under html/images/ and referenced
from html/index.html.


10. IMPORTANT NOTES FOR THE TAS
-------------------------------------------------------------

The required algorithms were implemented in
code/student_code.py.

The extra-credit adaptive RANSAC implementation is in
additional cells in code/proj3.ipynb.

The supplied notebook was used for running experiments
and generating visualizations.

RANSAC uses randomized sampling, so results may vary
between executions.

The 100-point visualization limit does not represent
the total number of detected inliers.

The HTML report contains the algorithm explanations,
matrix results, image visualizations, normalization
comparison, and adaptive RANSAC results.

No built-in OpenCV fundamental matrix estimator or
RANSAC estimator was used in the implemented algorithms.


11. SUBMISSION
-------------------------------------------------------------

From the main proj3 directory, generate the archive:

python zip_submission.py

The script creates:

submission.zip

Upload the submission archive to Marcie.

Submit the assignment using:

~ense812/bin/submit A03 submission.zip


END OF README
#############################################################
