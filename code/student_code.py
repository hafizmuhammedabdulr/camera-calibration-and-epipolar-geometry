import numpy as np


def calculate_projection_matrix(points_2d, points_3d):
    """
    To solve for the projection matrix. You need to set up a system of
    equations using the corresponding 2D and 3D points:

                                                      [ M11      [ u1
                                                        M12        v1
                                                        M13        .
                                                        M14        .
    [ X1 Y1 Z1 1 0  0  0  0 -u1*X1 -u1*Y1 -u1*Z1        M21        .
      0  0  0  0 X1 Y1 Z1 1 -v1*X1 -v1*Y1 -v1*Z1        M22        .
      .  .  .  . .  .  .  .    .     .      .       *   M23   =    .
      Xn Yn Zn 1 0  0  0  0 -un*Xn -un*Yn -un*Zn        M24        .
      0  0  0  0 Xn Yn Zn 1 -vn*Xn -vn*Yn -vn*Zn ]      M31        .
                                                        M32        un
                                                        M33 ]      vn ]

    Then you can solve this using least squares with np.linalg.lstsq() or SVD.
    Notice you obtain 2 equations for each corresponding 2D and 3D point
    pair. To solve this, you need at least 6 point pairs.

    Args:
    -   points_2d: A numpy array of shape (N, 2)
    -   points_2d: A numpy array of shape (N, 3)

    Returns:
    -   M: A numpy array of shape (3, 4) representing the projection matrix
    """

    # Placeholder M matrix. It leads to a high residual. Your total residual
    # should be less than 1.
    M = np.asarray([[0.1768, 0.7018, 0.7948, 0.4613],
                    [0.6750, 0.3152, 0.1136, 0.0480],
                    [0.1020, 0.1725, 0.7244, 0.9932]])

    ###########################################################################
    # TODO: YOUR PROJECTION MATRIX CALCULATION CODE HERE
    ###########################################################################

   
    num_points = points_2d.shape[0]

    A = np.zeros((2 * num_points, 11))
    b = np.zeros(2 * num_points)

    for i in range(num_points):
        X, Y, Z = points_3d[i]
        u, v = points_2d[i]

        A[2 * i] = [
            X, Y, Z, 1,
            0, 0, 0, 0,
            -u * X, -u * Y, -u * Z
        ]

        A[2 * i + 1] = [
            0, 0, 0, 0,
            X, Y, Z, 1,
            -v * X, -v * Y, -v * Z
        ]

        b[2 * i] = u
        b[2 * i + 1] = v

    solution, _, _, _ = np.linalg.lstsq(A, b, rcond=None)

    M = np.append(solution, 1).reshape(3, 4)


    ###########################################################################
    # END OF YOUR CODE
    ###########################################################################

    return M

def calculate_camera_center(M):
    """
    Returns the camera center matrix for a given projection matrix.

    The center of the camera C can be found by:

        C = -Q^(-1)m4

    where your project matrix M = (Q | m4).

    Args:
    -   M: A numpy array of shape (3, 4) representing the projection matrix

    Returns:
    -   cc: A numpy array of shape (1, 3) representing the camera center
            location in world coordinates
    """

    # Placeholder camera center. In the visualization, you will see this camera
    # location is clearly incorrect, placing it in the center of the room where
    # it would not see all of the points.
    cc = np.asarray([1, 1, 1])

    ###########################################################################
    # TODO: YOUR CAMERA CENTER CALCULATION CODE HERE
    ###########################################################################

    
    Q = M[:, :3]
    m4 = M[:, 3]

    cc = -np.linalg.solve(Q, m4)


    ###########################################################################
    # END OF YOUR CODE
    ###########################################################################

    return cc

def estimate_fundamental_matrix(points_a, points_b):
    """
    Calculates the fundamental matrix. Try to implement this function as
    efficiently as possible. It will be called repeatedly in part 3.

    You must normalize your coordinates through linear transformations as
    described on the project webpage before you compute the fundamental
    matrix.

    Args:
    -   points_a: A numpy array of shape (N, 2) representing the 2D points in
                  image A
    -   points_b: A numpy array of shape (N, 2) representing the 2D points in
                  image B

    Returns:
    -   F: A numpy array of shape (3, 3) representing the fundamental matrix
    """

    # Placeholder fundamental matrix
    F = np.asarray([[0, 0, -0.0004],
                    [0, 0, 0.0032],
                    [0, -0.0044, 0.1034]])

    ###########################################################################
    # TODO: YOUR FUNDAMENTAL MATRIX ESTIMATION CODE HERE
    ###########################################################################

   
    # Step 1: Normalize the coordinates of both images
    def normalize_points(points):
        mean = np.mean(points, axis=0)
        centered = points - mean

        distances = np.sqrt(np.sum(centered ** 2, axis=1))
        scale = np.sqrt(2) / np.mean(distances)

        T = np.array([
            [scale, 0, -scale * mean[0]],
            [0, scale, -scale * mean[1]],
            [0, 0, 1]
        ])

        homogeneous = np.column_stack(
            (points, np.ones(len(points)))
        )

        normalized = (T @ homogeneous.T).T

        return normalized[:, :2], T

    norm_a, T_a = normalize_points(points_a)
    norm_b, T_b = normalize_points(points_b)

    # Step 2: Construct the system of equations
    x1 = norm_a[:, 0]
    y1 = norm_a[:, 1]
    x2 = norm_b[:, 0]
    y2 = norm_b[:, 1]

    A = np.column_stack([
        x2 * x1, x2 * y1, x2,
        y2 * x1, y2 * y1, y2,
        x1, y1, np.ones(len(points_a))
    ])

    # Step 3: Estimate the fundamental matrix using SVD
    _, _, Vt = np.linalg.svd(A)

    F = Vt[-1].reshape(3, 3)

    # Step 4: Enforce rank 2
    U, S, Vt = np.linalg.svd(F)

    S[-1] = 0

    F = U @ np.diag(S) @ Vt

    # Step 5: Convert to original pixel coordinates
    F = T_b.T @ F @ T_a

    # Normalize the final matrix for consistency
    F = F / np.linalg.norm(F)


    ###########################################################################
    # END OF YOUR CODE
    ###########################################################################

    return F

def ransac_fundamental_matrix(matches_a, matches_b):
    """
    Find the best fundamental matrix using RANSAC on potentially matching
    points. Your RANSAC loop should contain a call to
    estimate_fundamental_matrix() which you wrote in part 2.

    If you are trying to produce an uncluttered visualization of epipolar
    lines, you may want to return no more than 100 points for either left or
    right images.

    Args:
    -   matches_a: A numpy array of shape (N, 2) representing the coordinates
                   of possibly matching points from image A
    -   matches_b: A numpy array of shape (N, 2) representing the coordinates
                   of possibly matching points from image B
    Each row is a correspondence (e.g. row 42 of matches_a is a point that
    corresponds to row 42 of matches_b)

    Returns:
    -   best_F: A numpy array of shape (3, 3) representing the best fundamental
                matrix estimation
    -   inliers_a: A numpy array of shape (M, 2) representing the subset of
                   corresponding points from image A that are inliers with
                   respect to best_F
    -   inliers_b: A numpy array of shape (M, 2) representing the subset of
                   corresponding points from image B that are inliers with
                   respect to best_F
    """

    # Placeholder values
    best_F = None
    inliers_a = np.empty((0, 2))
    inliers_b = np.empty((0, 2))

    ###########################################################################
    # TODO: YOUR RANSAC CODE HERE
    ###########################################################################

    # RANSAC parameters
    num_iterations = 3000
    sample_size = 8
    threshold = 1.5

    num_matches = matches_a.shape[0]

    if num_matches < sample_size:
        raise ValueError("At least 8 matches are required.")

    best_inlier_mask = np.zeros(num_matches, dtype=bool)
    best_inlier_count = 0

    # Convert points to homogeneous coordinates
    points_a_h = np.column_stack(
        (matches_a, np.ones(num_matches))
    )
    points_b_h = np.column_stack(
        (matches_b, np.ones(num_matches))
    )

    # Repeat RANSAC to find the best fundamental matrix
    for i in range(num_iterations):

        # Randomly select 8 matching point pairs
        indices = np.random.choice(
            num_matches, sample_size, replace=False
        )

        sample_a = matches_a[indices]
        sample_b = matches_b[indices]

        # Estimate fundamental matrix from the sample
        F = estimate_fundamental_matrix(sample_a, sample_b)

        # Compute epipolar lines in image B
        lines_b = (F @ points_a_h.T).T

        # Compute epipolar lines in image A
        lines_a = (F.T @ points_b_h.T).T

        # Compute point-to-line distances
        errors = np.abs(
            np.sum(points_b_h * lines_b, axis=1)
        )

        distances_b = errors / np.maximum(
            np.linalg.norm(lines_b[:, :2], axis=1), 1e-12
        )

        distances_a = errors / np.maximum(
            np.linalg.norm(lines_a[:, :2], axis=1), 1e-12
        )

        # Symmetric epipolar distance
        distances = (distances_a + distances_b) / 2

        # Identify inliers
        inlier_mask = distances < threshold
        inlier_count = np.sum(inlier_mask)

        # Keep the matrix with the most inliers
        if inlier_count > best_inlier_count:
            best_inlier_count = inlier_count
            best_inlier_mask = inlier_mask.copy()
            best_F = F.copy()

    # Refine the model using all detected inliers

    # Check that enough inliers were found
    if best_inlier_count < 8:
        raise ValueError("Not enough RANSAC inliers found.")

    # Improve F using the detected inliers
    best_F = estimate_fundamental_matrix(
        matches_a[best_inlier_mask],
        matches_b[best_inlier_mask]
    )

    # Calculate epipolar lines using improved F
    lines_b = (best_F @ points_a_h.T).T
    lines_a = (best_F.T @ points_b_h.T).T

    errors = np.abs(
        np.sum(points_b_h * lines_b, axis=1)
    )

    distances_a = errors / np.maximum(
        np.linalg.norm(lines_a[:, :2], axis=1), 1e-12
    )

    distances_b = errors / np.maximum(
        np.linalg.norm(lines_b[:, :2], axis=1), 1e-12
    )

    distances = (distances_a + distances_b) / 2

    # Identify inliers for the improved matrix
    best_inlier_mask = distances < threshold
    best_inlier_count = np.sum(best_inlier_mask)


    # Select inlier correspondences for visualization
    inliers_a = matches_a[best_inlier_mask]
    inliers_b = matches_b[best_inlier_mask]
    print("Total possible matches:", num_matches)
    print("RANSAC inliers:", best_inlier_count)
    print("RANSAC outliers:", num_matches - best_inlier_count)
    print("Inlier percentage:", round(100 * best_inlier_count / num_matches, 2), "%")

    # Limit displayed matches to 100
    if len(inliers_a) > 100:
        selected = np.random.choice(
            len(inliers_a), 100, replace=False
        )

        inliers_a = inliers_a[selected]
        inliers_b = inliers_b[selected]


    ###########################################################################
    # END OF YOUR CODE
    ###########################################################################

    return best_F, inliers_a, inliers_b