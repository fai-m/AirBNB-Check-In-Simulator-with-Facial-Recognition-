import cv2
# Used to access the webcam and the pre-trained face detection model
import numpy as np
# Used for numerical computations and normalising image data

# Preprocessing images before passing them through the neural network for face recognition
def preprocess_image(img_path, target_size=(224, 224)):
    image = cv2.imread(img_path)
    if image is None:
        print("Error: Image not found at", img_path)
        return None

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)      # Converting image to grayscale

    # Loading and using the pre-trained Haar cascade model for face detection
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    face_cascade = cv2.CascadeClassifier(cascade_path)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(100, 100))

    if len(faces) != 0:
        faces = sorted(faces, key=lambda x: x[2] * x[3], reverse=True)
        (x, y, w, h) = faces[0]

        # Adding padding to ensure some background around the face
        pad = int(0.1 * w)
        x = max(0, x - pad)
        y = max(0, y - pad)
        w = w + 2 * pad
        h = h + 2 * pad

        # Cropping the image to the detected face region
        cropped = image[y:y + h, x:x + w]
    else:
        # If no face is detected, the entire image is used
        cropped = image

    resized = cv2.resize(cropped, target_size)      # Resizing Image
    normalised = resized.astype("float32") / 255.0      # Normalising Pixel Values
    processed = np.expand_dims(normalised, axis=0)      # Expanding the dimensions to fit the expected input shape

    return processed
