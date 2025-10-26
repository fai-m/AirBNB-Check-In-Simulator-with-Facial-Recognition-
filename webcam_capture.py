import cv2
import os

# Capturing photos from the device's webcam for face registration
def open_webcam_multi(model_name):
    if not os.path.exists('captured_frames'):  # Creating directory if it didn't exist
        os.makedirs('captured_frames')

    cam = cv2.VideoCapture(0)  # Opening the webcam
    if not cam.isOpened():
        print("Error: Could not open webcam.")
        return []

    img_paths = []  # Initialising list to store captured image paths

    while True:
        ret, frame = cam.read()  # Capturing frame from webcam
        if not ret:
            print("Failed to grab image.")
            break

        # Displaying the webcam feed with instructions
        cv2.imshow('Continue Booking - Press SPACE to take photos, ESC to finish', frame)

        key = cv2.waitKey(1)
        if key == 32:      # SPACE key pressed → Taking a screenshot
            img_path = f"captured_frames/{model_name}_booking_{len(img_paths) + 1}.png"
            cv2.imwrite(img_path, frame)  # Saving the captured frame as an image
            print("Screenshot taken:", img_path)
            img_paths.append(img_path)  # Storing the image path in the list

        elif key == 27:    # ESC key pressed → Finishing capturing process
            print("ESC key pressed, uploading images.")
            break

    cam.release()  # Releasing the webcam
    cv2.destroyAllWindows()  # Closing the OpenCV window

    return img_paths  # Returning the list of captured image paths
