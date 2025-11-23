import cv2
import numpy as np
from skimage.metrics import structural_similarity as ssim
import matplotlib.pyplot as plt

#reading original image
origImg = cv2.imread('inJ.jpg')

#converting image from bgr to grayscale
gray_image=cv2.cvtColor(origImg, cv2.COLOR_BGR2GRAY)
#saving the image
plt.imsave('Original Grayscale.jpg', gray_image, cmap='gray', format='jpg')

#Canny filtering edge detection
canny_img = cv2.Canny(gray_image, 20, 22, edges=None, apertureSize=3)
#printing the image
cv2.namedWindow("Canny image", cv2.WINDOW_NORMAL)
cv2.imshow("Canny image", canny_img)
#saving the image
plt.imsave('Canny.jpg', canny_img, cmap='gray', format='jpg')
cv2.waitKey()
cv2.destroyAllWindows()

#entering gaussian noise
dst = np.empty_like(origImg)
noise = cv2.randn(dst, (0,0,0), (20,20,20))
gauss_noise = cv2.addWeighted(origImg, 0.5, noise, 0.5, 30)
#converting the gauss img from bgr to gray
gray_gauss=cv2.cvtColor(gauss_noise, cv2.COLOR_BGR2GRAY)
#printing the image
cv2.namedWindow("Gauss Image", cv2.WINDOW_NORMAL)
cv2.imshow("Gauss Image", gray_gauss)
#saving the image
plt.imsave('Gauss.jpg', gray_gauss, cmap='gray', format='jpg')
cv2.waitKey()

#try to eliminate gaussian noise by applying a 5x5 filter
kernel = np.ones((5,5), np.float32)/25
corrected_gray = cv2.filter2D(gray_gauss,-1, kernel)
#print the image
cv2.namedWindow("Corrected Image", cv2.WINDOW_NORMAL)
cv2.imshow("Corrected Image", corrected_gray)
#saving the image
plt.imsave('Corrected.jpg', corrected_gray, cmap='gray', format='jpg')
cv2.waitKey()
cv2.destroyAllWindows()

#edge detection with canny on corrected image
canny_corrected = cv2.Canny(corrected_gray, 20, 22, edges=None, apertureSize=3)
#print the image
cv2.namedWindow("Canny Corrected Image", cv2.WINDOW_NORMAL)
cv2.imshow("Canny Corrected Image", canny_corrected)
#saving the image
plt.imsave('Canny Corrected.jpg', canny_corrected, cmap='gray', format='jpg')
cv2.waitKey()
cv2.destroyAllWindows()

#mean squared error function
def mse(imageA, imageB):
    #calculating error
	err = np.sum((imageA.astype("float") - imageB.astype("float")) ** 2)
	err /= float(imageA.shape[0] * imageA.shape[1])
	# return the MSE, the lower the error, the more "similar" the two images are
	return err

#compairing two images with mse or ssim
def compare_images(imageA, imageB, title):
	# compute the mean squared error and structural similarity index for the images
	m = mse(imageA, imageB)
	s = ssim(imageA, imageB)
	# setup the figure
	fig = plt.figure(title)
	plt.suptitle("MSE: %.2f, SSIM: %.2f" % (m, s))
	# show first image
	ax = fig.add_subplot(1, 2, 1)
	plt.imshow(imageA, cmap = plt.cm.gray)
	plt.axis("off")
	# show the second image
	ax = fig.add_subplot(1, 2, 2)
	plt.imshow(imageB, cmap = plt.cm.gray)
	plt.axis("off")
	# show the images
	plt.show()

# initialize the figure
fig = plt.figure("Images")
images = ("Original Canny", canny_img), ("Corrected Canny", canny_corrected)
# loop over the images
for (i, (name, image)) in enumerate(images):
	# show the image
	ax = fig.add_subplot(1, 3, i + 1)
	ax.set_title(name)
	plt.imshow(image, cmap = plt.cm.gray)
	plt.axis("off")
# show the figure
plt.show()
# call compare_images function to compare the images
compare_images(canny_img, canny_corrected, "Original vs. Corrected")

#applying some morphological operators
kernel = np.ones((3,3), np.uint8)
#erosion
Erode = cv2.erode(gray_gauss,kernel=kernel,iterations=1)
#printing the image
cv2.namedWindow("Erode image", cv2.WINDOW_NORMAL)
cv2.imshow("Erode image", Erode)
#saving the image
plt.imsave('Eroded.jpg', Erode, cmap='gray', format='jpg')
cv2.waitKey()

#opening
Opened = cv2.morphologyEx(gray_gauss, cv2.MORPH_OPEN, kernel)
#printing the image
cv2.namedWindow("Opened image", cv2.WINDOW_NORMAL)
cv2.imshow("Opened image", Opened)
#saving the image
plt.imsave('Opened.jpg', Opened, cmap='gray', format='jpg')
cv2.waitKey()
cv2.destroyAllWindows()

#canny edge detection on eroded and opened image
canny_erosion = cv2.Canny(Erode, 20, 22, edges=None, apertureSize=3)
canny_opened = cv2.Canny(Opened, 20, 22, edges=None, apertureSize=3)
# initialize the figure
fig = plt.figure("Images")
images = ("Original Canny", canny_img), ("Erosion Canny", canny_erosion)
# loop over the images
for (i, (name, image)) in enumerate(images):
	# show the image
	ax = fig.add_subplot(1, 3, i + 1)
	ax.set_title(name)
	plt.imshow(image, cmap = plt.cm.gray)
	plt.axis("off")
# show the figure
plt.show()
# compare the eroded img to the original
compare_images(canny_img, canny_erosion, "Original vs. Erosion")
# initialize the figure
fig = plt.figure("Images")
images = ("Original Canny", canny_img), ("Opened Canny", canny_opened)
# loop over the images
for (i, (name, image)) in enumerate(images):
	# show the image
	ax = fig.add_subplot(1, 3, i + 1)
	ax.set_title(name)
	plt.imshow(image, cmap = plt.cm.gray)
	plt.axis("off")
# show the figure
plt.show()
# compare the opened img to the original
compare_images(canny_img, canny_opened, "Original vs. Opened")