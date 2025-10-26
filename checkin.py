# Importing necessary GUI components for the check-in process
from customtkinter import CTkToplevel, CTkLabel, CTkButton, CTkEntry, set_appearance_mode

# Used for accessing the webcam and performing image processing
import cv2
import os

# Used for handling database interactions
import sqlite3

# Used for numerical computations and normalising image data
import numpy as np

# Used for loading the trained face recognition model and making predictions
import tensorflow as tf

# Used for serialising and deserialising face embeddings
import pickle

# Creating the Check-In class for handling the check-in process
class CheckIn:
    def __init__(self, master):
        # Creating the check-in window
        self.master = master
        self.check_in_window = CTkToplevel(master)
        self.check_in_window.title("Check-In")
        self.check_in_window.geometry("1000x260")
        set_appearance_mode("Light")
        self.check_in_window.attributes('-topmost', True)

        # Creating the title label for the check-in window
        title_label = CTkLabel(self.check_in_window, text="Check-In", font=("Arial", 28, "bold"))
        title_label.grid(row=0, column=0, columnspan=4, pady=20)

        # Creating the input fields for user details
        email_label = CTkLabel(self.check_in_window, text="Email:", font=("Arial Bold", 14))
        email_label.grid(row=1, column=0, padx=20, pady=10, sticky="w")
        self.email_entry = CTkEntry(self.check_in_window, width=250)
        self.email_entry.grid(row=1, column=1, padx=10, pady=10)

        phone_label = CTkLabel(self.check_in_window, text="Phone Number:", font=("Arial Bold", 14))
        phone_label.grid(row=1, column=2, padx=20, pady=10, sticky="w")
        self.phone_entry = CTkEntry(self.check_in_window, width=250)
        self.phone_entry.grid(row=1, column=3, padx=10, pady=10)

        booking_label = CTkLabel(self.check_in_window, text="Booking Reference:", font=("Arial Bold", 14))
        booking_label.grid(row=2, column=0, padx=20, pady=10, sticky="w")
        self.booking_entry = CTkEntry(self.check_in_window, width=250)
        self.booking_entry.grid(row=2, column=1, padx=10, pady=10)

        dob_label = CTkLabel(self.check_in_window, text="Date of Birth (DD/MM/YYYY):", font=("Arial Bold", 14))
        dob_label.grid(row=2, column=2, padx=20, pady=10, sticky="w")
        self.dob_entry = CTkEntry(self.check_in_window, width=250)
        self.dob_entry.grid(row=2, column=3, padx=10, pady=10)

        # Creating the 'Find Booking' button
        find_booking_button = CTkButton(self.check_in_window, text="Find Booking", command=self.find_booking,
                                        width=200, height=40, corner_radius=14, font=("Arial Bold", 16),
                                        fg_color="#FF5A5F", text_color="white")
        find_booking_button.grid(row=3, column=0, columnspan=4, pady=30)

    # Function to find a booking in the database
    def find_booking(self):
        # Retrieving user input from entry fields
        user_email = self.email_entry.get()
        user_phone = self.phone_entry.get()
        user_dob = self.dob_entry.get()
        user_reference = self.booking_entry.get()

        # Connecting to the database to retrieve booking details
        conn = sqlite3.connect("bookings.db")
        cursor = conn.cursor()
        cursor.execute('''
            SELECT id, face_embedding FROM bookings
            WHERE email = ? AND phone = ? AND dob = ? AND booking_reference = ?
        ''', (user_email, user_phone, user_dob, user_reference))
        record = cursor.fetchone()
        conn.close()

        if record and record[1]:
            booking_id = record[0]
            stored_blob = record[1]

            # Creating the face verification window
            verify_window = CTkToplevel(self.check_in_window)
            verify_window.title("Face Verification")
            verify_window.geometry("350x150")
            verify_window.attributes('-topmost', True)

            verify_label = CTkLabel(verify_window, text="Booking found.\nPlease verify your face.",
                                    font=("Arial Bold", 16))
            verify_label.pack(pady=20)

            def on_verify_ok():
                verify_window.destroy()

                # Opening the webcam for face verification
                cap = cv2.VideoCapture(0)
                if not cap.isOpened():
                    print("Error: Could not open webcam for verification.")
                    return

                # Loading the pre-trained face recognition model
                model_file = "mobilenetv2_embedding_model.h5"
                if not os.path.exists(model_file):
                    print("Error: Trained model not found.")
                    cap.release()
                    cv2.destroyAllWindows()
                    return

                model = tf.keras.models.load_model(model_file,
                                                   custom_objects={'mse': tf.keras.losses.MeanSquaredError()})
                print("Loaded model from", model_file)

                stored_embedding = pickle.loads(stored_blob)  # Loading the stored face embedding
                threshold = 0.985  # Setting the similarity threshold
                match_found = False

                while True:
                    ret, frame = cap.read()
                    if not ret:
                        print("Failed to grab frame.")
                        break

                    cv2.imshow('Check-in Face Verification', frame)

                    # Saving the captured frame temporarily for processing
                    temp_filename = "temp_checkin_frame.png"
                    cv2.imwrite(temp_filename, frame)
                    from image_processing import preprocess_image
                    processed = preprocess_image(temp_filename, target_size=(224, 224))
                    os.remove(temp_filename)

                    if processed is None:
                        print("Error processing frame.")
                        continue

                    # Comparing the captured face embedding with the stored one
                    new_embedding = model.predict(processed)[0]
                    similarity = np.dot(new_embedding, stored_embedding) / (
                        np.linalg.norm(new_embedding) * np.linalg.norm(stored_embedding))
                    print(f"Cosine similarity: {similarity:.4f}")

                    if similarity >= threshold:
                        match_found = True
                        break

                    if cv2.waitKey(100) & 0xFF == 27:  # Pressing ESC to exit
                        break

                cap.release()
                cv2.destroyAllWindows()

                if match_found:
                    # Updating the booking's check-in status and logging the check-in event
                    conn = sqlite3.connect("bookings.db")
                    cursor = conn.cursor()
                    cursor.execute("UPDATE bookings SET checked_in = 1 WHERE id = ?", (booking_id,))
                    cursor.execute("INSERT INTO checkin_logs (booking_id) VALUES (?)", (booking_id,))
                    conn.commit()
                    conn.close()

                    # Displaying the success message
                    success_window = CTkToplevel(self.check_in_window)
                    success_window.title("Check-in Status")
                    success_window.geometry("550x150")
                    success_window.attributes('-topmost', True)
                    message = "Match found, check-in successful! Enjoy your stay."
                    success_label = CTkLabel(success_window, text=message, font=("Arial Bold", 16))
                    success_label.pack(pady=20)
                    ok_button = CTkButton(success_window, text="OK", command=success_window.destroy,
                                          corner_radius=14, width=100, height=35,
                                          font=("Arial Bold", 14), fg_color="#FF5A5F", text_color="white")
                    ok_button.pack(pady=10)
                else:
                    # Displaying an error message if verification fails
                    error_window = CTkToplevel(self.check_in_window)
                    error_window.title("Verification Failed")
                    error_window.geometry("350x150")
                    error_window.attributes('-topmost', True)
                    error_label = CTkLabel(error_window, text="Face verification failed.\nPlease try again.",
                                           font=("Arial Bold", 16))
                    error_label.pack(pady=20)
                    ok_button = CTkButton(error_window, text="OK", command=error_window.destroy,
                                          corner_radius=14, width=100, height=35,
                                          font=("Arial Bold", 14), fg_color="#FF5A5F", text_color="white")
                    ok_button.pack(pady=10)

            verify_ok_button = CTkButton(verify_window, text="OK", command=on_verify_ok,
                                         corner_radius=14, width=100, height=35,
                                         font=("Arial Bold", 14), fg_color="#FF5A5F", text_color="white")
            verify_ok_button.pack(pady=10)
        else:
            # Displaying a window if no matching booking was found
            error_window = CTkToplevel(self.check_in_window)
            error_window.title("Error")
            error_window.geometry("300x150")
            self.check_in_window.attributes('-topmost', False)
            error_window.attributes('-topmost', True)
            message = "Details not found. Please try again."
            error_label = CTkLabel(error_window, text=message, font=("Arial Bold", 16))
            error_label.pack(pady=20)
            ok_button = CTkButton(error_window, text="OK", command=error_window.destroy,
                                  corner_radius=14, width=100, height=35,
                                  font=("Arial Bold", 14), fg_color="#FF5A5F", text_color="white")
            ok_button.pack(pady=10)

# Initialising the check-in process from the main programme
def checkIn(master):
    CheckIn(master)
