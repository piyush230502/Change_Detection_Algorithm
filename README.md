# Change Detection Algorithm

## Description

This project implements a change detection algorithm using OpenCV in Python. It is designed to identify and highlight differences between two images, often referred to as a "before" and "after" pair. The script processes all image pairs found in the `input` directory, detects the changes, and saves the "after" image with the detected changes highlighted by red bounding boxes into the `output` directory. This is useful for various applications such as monitoring, surveillance, and quality control, where automatically detecting alterations between two image states is crucial.

## Workflow

The change detection process follows these steps:

1.  **Image Loading:** The script iterates through all images in the `input` folder. It identifies "before" images (e.g., `1.jpg`) and finds their corresponding "after" images (e.g., `1~2.jpg`).

2.  **Grayscale Conversion:** Both the "before" and "after" images are converted to grayscale. This simplifies the subsequent image processing steps by reducing the complexity of the data from three color channels to a single intensity channel.

3.  **Difference Calculation:** The absolute difference between the two grayscale images is computed. This results in a new image where the pixel intensities represent the magnitude of the changes between the original images.

4.  **Thresholding:** The difference image is converted into a binary image by applying a fixed threshold. Pixels with a difference greater than the threshold are set to white (255), and those below are set to black (0). This step isolates the significant changes.

5.  **Dilation:** A dilation operation is performed on the binary image. This helps to fill in small holes and connect nearby regions of change, making the detected areas more solid and easier to identify.

6.  **Contour Detection:** The script finds the contours of the white regions in the dilated image. Each contour corresponds to a detected area of change.

7.  **Bounding Box Filtering and Drawing:** Contours with a small area are filtered out to remove noise. For the remaining significant contours, a bounding box is calculated and drawn on the original "after" image in red.

8.  **Output Generation:** The final "after" image, now with the changes highlighted, is saved to the `output` directory with a `_diff.jpg` suffix.

## Execution Process

To run this project, follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd Change_Detection_Algorithm
    ```

2.  **Set up the environment:**
    It is recommended to use a virtual environment.
    ```bash
    python -m venv venv
    venv\Scripts\activate  # On Windows
    # source venv/bin/activate  # On macOS/Linux
    ```

3.  **Install dependencies:**
    Install the required Python libraries using the `requirements.txt` file.
    ```bash
    pip install -r requirements.txt
    ```

4.  **Prepare input images:**
    Place your "before" and "after" image pairs in the `input` directory. The "after" image must be named by appending `~2` to the "before" image's name (e.g., `image1.jpg` and `image1~2.jpg`).

5.  **Run the script:**
    Execute the main application script.
    ```bash
    python app.py
    ```

6.  **View the results:**
    The processed images with the detected changes highlighted will be saved in the `output` directory.
