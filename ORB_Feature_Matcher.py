import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt


def match_images_orb(drone_img_path, satellite_map_path, ratio_thresh=0.75):
    # 1. Load both images in grayscale (intensity-only for fast gradient detection)
    img_drone = cv.imread(drone_img_path, cv.IMREAD_GRAYSCALE)
    img_sat = cv.imread(satellite_map_path, cv.IMREAD_GRAYSCALE)

    if img_drone is None or img_sat is None:
        print("Error: Could not load one or both images. Check file paths.")
        return

    # 2. Initialize ORB detector (extracts up to 1000 scale- & rotation-invariant keypoints)
    orb = cv.ORB_create(nfeatures=1000)

    # 3. Detect keypoints (kp) and compute 256-bit binary descriptors (des)
    kp1, des1 = orb.detectAndCompute(img_drone, None)
    kp2, des2 = orb.detectAndCompute(img_sat, None)

    if des1 is None or des2 is None or len(des2) < 2:
        print("Not enough features extracted to perform matching.")
        return

    # 4. Initialize Brute-Force Matcher with Hamming distance (crossCheck must be False for knnMatch)
    bf = cv.BFMatcher(cv.NORM_HAMMING, crossCheck=False)

    # 5. Find the 2 nearest neighbors (k=2) in satellite map for each drone descriptor
    raw_matches = bf.knnMatch(des1, des2, k=2)

    # 6. Apply Lowe's Ratio Test to reject ambiguous matches
    good_matches = []
    for pair in raw_matches:
        if len(pair) == 2:
            m, n = pair  # m = closest match, n = second-closest match
            if m.distance < ratio_thresh * n.distance:
                good_matches.append(m)

    # 7. Geometric Verification via RANSAC Homography & Center Estimation
    inlier_matches = good_matches
    if len(good_matches) >= 4:
        pts_drone = np.float32([kp1[m.queryIdx].pt for m in good_matches]).reshape(-1, 1, 2)
        pts_sat = np.float32([kp2[m.trainIdx].pt for m in good_matches]).reshape(-1, 1, 2)

        # Estimate 3x3 planar homography matrix H while filtering geometric outliers via RANSAC
        H, mask = cv.findHomography(pts_drone, pts_sat, cv.RANSAC, 5.0)

        if mask is not None:
            matches_mask = mask.ravel().tolist()
            inlier_matches = [m for m, is_inlier in zip(good_matches, matches_mask) if is_inlier]
            inlier_pts_sat = pts_sat[mask.ravel() == 1].reshape(-1, 2)

            if len(inlier_pts_sat) > 0:
                center_x = np.mean(inlier_pts_sat[:, 0])
                center_y = np.mean(inlier_pts_sat[:, 1])
                print(
                    f"Localization Successful ({len(inlier_matches)} geometric inliers)! "
                    f"Drone Center on Map: X={center_x:.2f}, Y={center_y:.2f}"
                )
    elif len(good_matches) > 0:
        pts_sat = np.float32([kp2[m.trainIdx].pt for m in good_matches])
        center_x, center_y = np.mean(pts_sat[:, 0]), np.mean(pts_sat[:, 1])
        print(f"Weak Match (<4 points): Approximate Center X={center_x:.2f}, Y={center_y:.2f}")
    else:
        print("No confident matches passed Lowe's ratio test.")

    # 8. Visualize confident inlier correspondences side-by-side
    img_matches = cv.drawMatches(
        img_drone, kp1, img_sat, kp2, inlier_matches, None,
        flags=cv.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS
    )

    plt.figure(figsize=(15, 8))
    plt.imshow(img_matches)
    plt.title(f"ORB + Lowe's Ratio Test + RANSAC: {len(inlier_matches)} Verified Matches")
    plt.axis("off")
    plt.show()


if __name__ == "__main__":
    match_images_orb("drone_photo.jpg", "satellite_map.jpg")
