import os
import cv2
import numpy as np

# Define paths
input_folder = r'E:\INTERNSHIP_PROJECTS\Change_Detection_Algorithm\input'
output_folder = r'E:\INTERNSHIP_PROJECTS\Change_Detection_Algorithm\output'
os.makedirs(output_folder, exist_ok=True)

# Get all "before" images
before_images = [f for f in os.listdir(input_folder) if '~2' not in f and f.endswith('.jpg')]

for before_file in before_images:
    before_path = os.path.join(input_folder, before_file)
    after_file = before_file.replace('.jpg', '~2.jpg')
    after_path = os.path.join(input_folder, after_file)

    # Check if the corresponding "after" image exists
    if not os.path.exists(after_path):
        print(f"Missing after image for {before_file}")
        continue

    # Load images
    before = cv2.imread(before_path)
    after = cv2.imread(after_path)

    # Convert to grayscale
    before_gray = cv2.cvtColor(before, cv2.COLOR_BGR2GRAY)
    after_gray = cv2.cvtColor(after, cv2.COLOR_BGR2GRAY)

    # Compute absolute difference
    diff = cv2.absdiff(before_gray, after_gray)

    # Threshold to binary image
    _, thresh = cv2.threshold(diff, 30, 255, cv2.THRESH_BINARY)

    # Dilate to fill in holes and better detect regions
    kernel = np.ones((5, 5), np.uint8)
    dilated = cv2.dilate(thresh, kernel, iterations=2)

    # Find contours of the differences
    contours, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # Draw bounding boxes on the AFTER image
    for cnt in contours:
        if cv2.contourArea(cnt) > 500:  # Filter small areas
            x, y, w, h = cv2.boundingRect(cnt)
            cv2.rectangle(after, (x, y), (x + w, y + h), (0, 0, 255), 2)

    # Save output
    output_path = os.path.join(output_folder, before_file.replace('.jpg', '_diff.jpg'))
    cv2.imwrite(output_path, after)
    print(f"Saved: {output_path}")
# This script processes pairs of images in a specified input folder,