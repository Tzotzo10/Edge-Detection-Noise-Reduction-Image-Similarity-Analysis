🖼️ Edge Detection, Noise Reduction & Image Similarity Analysis

This project applies classical image processing techniques to explore the effects of noise, filtering, morphological operations, and edge detection. The program evaluates and compares image quality using MSE (Mean Squared Error) and SSIM (Structural Similarity Index) while visualizing how preprocessing affects Canny edge detection.

📌 Features

🔹 Convert original image to grayscale
🔹 Apply Gaussian noise to image
🔹 Reduce noise using a 5×5 average filter
🔹 Detect edges using Canny Edge Detection
🔹 Apply morphological filtering (Erosion & Opening)
🔹 Compare images using:

📉 MSE (Mean Squared Error)

🔍 SSIM (Structural Similarity Index)

🔹 Save all intermediate results and comparisons

📂 Workflow Overview
Step	Operation	Output
1	Load & grayscale original	Original Grayscale.jpg
2	Canny edge detection	Canny.jpg
3	Add Gaussian noise	Gauss.jpg
4	Remove noise (filter 5×5)	Corrected.jpg
5	Canny after filtering	Canny Corrected.jpg
6	Morphological erosion	Eroded.jpg
7	Morphological opening	Opened.jpg
8	Canny after erosion/opening	(shown via window + MSE/SSIM comparison)
🔧 Requirements

Install required packages:

pip install opencv-python numpy matplotlib scikit-image

▶️ How to Run

Place your input image as inJ.jpg in the working directory, then run:

python edgedetection.py

🧮 Evaluation Metrics
📉 Mean Squared Error (MSE)

Measures numeric error per pixel.

Lower values mean higher similarity.

🔍 Structural Similarity Index (SSIM)

Measures structural resemblance.

Range: -1 to 1 (1 = identical images)

The program displays:

MSE: XX.XX, SSIM: XX.XX


alongside compared images.

🔬 Methods Applied
Technique	Purpose
Canny Edge Detection	Detect edges using intensity gradients
Gaussian Noise	Simulate real-world image degradation
Averaging Filter (5×5)	Reduce random noise
Erosion	Thin objects, remove noise
Opening (Erosion + Dilation)	Remove small objects without distorting shapes
📌 Notes

Filters significantly affect edge detection results.

Morphological opening reduces false edges caused by noise.

SSIM is a more perceptually accurate comparison than MSE.