import cv2
import numpy as np



# Grayscale filter with parameters image path
def grayscale_image(image_path: str) -> str:
    image = cv2.imread(image_path)
    processed = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    processed_path = image_path.replace(".jpg", "_grayscale.jpg")
    processed_path = processed_path.replace("input", "output")
    cv2.imwrite(processed_path, processed)
    return processed_path

# Box filter with parameters image path and kernel size
def box_filter(image_path: str,kernel_size: int)-> str:
    image= cv2.imread(image_path)
    processed= cv2.blur(image,(kernel_size,kernel_size))
    processed_path= image_path.replace(".jpg",f"_{kernel_size}_box_filter.jpg")
    processed_path= processed_path.replace("input","output")
    cv2.imwrite(processed_path,processed)
    return processed_path



# Gaussian Blur filter with parameters image path and kernel size
def gaussian_blur(image_path: str, kernel_size: int) -> str:
    image = cv2.imread(image_path)
    processed = cv2.GaussianBlur(image, (kernel_size, kernel_size), 0)
    processed_path = image_path.replace(".jpg", f"_{kernel_size}_gaussian_blur.jpg")
    processed_path = processed_path.replace("input", "output")
    cv2.imwrite(processed_path, processed)
    return processed_path

