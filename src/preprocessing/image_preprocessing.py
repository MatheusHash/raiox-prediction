import cv2
import numpy as np

def normalize_image(image):
    return cv2.normalize(image, None, 0, 255, cv2.NORM_MINMAX)


def apply_clahe(image):
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    return clahe.apply(image)


def remove_noise(image):
    return cv2.GaussianBlur(image, (5, 5), 0)


def preprocess_image(image):
    image = normalize_image(image)
    image = apply_clahe(image)
    image = remove_noise(image)
    return image