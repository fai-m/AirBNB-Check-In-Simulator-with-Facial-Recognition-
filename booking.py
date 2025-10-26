# Importing necessary GUI components
from customtkinter import CTkToplevel, CTkLabel, CTkButton, CTkEntry, CTkFrame, set_appearance_mode
# Used for image processing and display
from PIL import Image, ImageTk
# Used for numerical operations
import numpy as np
# Used for loading the trained face recognition model and predictions
import tensorflow as tf
# Used for communicating/working with the database
import sqlite3
# Used for serializing objects
import pickle
# Used for any file or system operations
import os

#Importing the subroutines needed from other scripts
from webcam_capture import open_webcam_multi
from image_processing import preprocess_image
from utilities import generate_booking_reference
from email_service import send_booking_email

class Booking:
    # Class to handle the booking process and GUI interactions
    def __init__(self, master):
        self.master = master
        self.booking_window = CTkToplevel(master)
        self.booking_window.title("Available Bookings")
        self.booking_window.geometry("1584x900")
        set_appearance_mode("Light")
        self.booking_window.attributes('-topmost', True)
        self.create_available_bookings()

    def create_available_bookings(self):
        # Creating and display the available bookings window with property listings
        title_label = CTkLabel(self.booking_window, text="Available Bookings", font=("Arial", 28, "bold"))
        title_label.pack(pady=20)
        bookings_data = [
            {
                "image": "image6r5r651.png",
                "location": "Hanoi, Vietnam",
                "details": "Lux Penthouse\n3 bedrooms, 3 bathrooms\n£120 per night\n\nIncludes: Bar, Gym, Jacuzzi\n",
                "rating": "4.7 ★",
            },
            {
                "image": "image2.png",
                "location": "Paris, France",
                "details": "Apartment\n3 bedrooms, 2 bathrooms\n£230 per night\n\nIncludes: Spa, Restaurant\n",
                "rating": "4.5 ★",
            },
            {
                "image": "image3.png",
                "location": "Lisbon, Portugal",
                "details": "Villa\n5 bedrooms, 4 bathrooms\n£700 per night\n\nIncludes: Pool, Sauna, Bar\n",
                "rating": "5 ★",
            },
            {
                "image": "image4.png",
                "location": "Venice, Italy",
                "details": "Canal View Apartment\n2 bedrooms, 1 bathroom\n£300 per night\n\nIncludes: Balcony, Gondola access\n",
                "rating": "4.8 ★",
            },
            {
                "image": "image5.png",
                "location": "Riyadh, Saudi Arabia",
                "details": "Luxury Villa\n6 bedrooms, 5 bathrooms\n£1200 per night\n\nIncludes: Private pool, desert tours\n",
                "rating": "5 ★",
            },
        ]
        # Creating a frame to hold all booking cards
        booking_frame = CTkFrame(self.booking_window, fg_color="#F5F5F5")
        booking_frame.pack(pady=10, padx=10, fill="both", expand=True)
        row = 0
        col = 0
        max_columns = 3
        # Looping through each booking to create a card with its details
        for booking in bookings_data:
            card_frame = CTkFrame(booking_frame, corner_radius=15, fg_color="white", width=450, height=550)
            card_frame.grid_propagate(False)
            card_frame.grid(row=row, column=col, padx=20, pady=20, sticky="nsew")
            col += 1
            if col >= max_columns:
                col = 0
                row += 1
            try:
                image = Image.open(booking["image"]).resize((400, 220))
                img = ImageTk.PhotoImage(image)
            except FileNotFoundError:
                img = None
            # Displaying the booking image
            img_label = CTkLabel(card_frame, image=img, text="")
            img_label.image = img
            img_label.pack(pady=(10, 10))
            # Displaying the booking location
            location_label = CTkLabel(card_frame, text=booking["location"], font=("Arial", 24, "bold"))
            location_label.pack(pady=5)
            # Displaying the booking details
            details_label = CTkLabel(card_frame, text=booking["details"], font=("Arial", 17),
                                      justify="left", text_color="#332f2e", wraplength=400)
            details_label.pack(pady=10)
            # Displaying the booking rating
            rating_label = CTkLabel(card_frame, text=booking["rating"], font=("Arial", 16, "bold"),
                                     fg_color="gold", text_color="black", corner_radius=7,
                                     width=90, height=27)
            rating_label.pack(pady=5)
            # Button to proceed with reserving the selected booking
            book_button = CTkButton(card_frame, text="Reserve", corner_radius=7, width=88, height=33,
                                    font=("Arial", 16, "bold"), fg_color="#FF5A5F", text_color="white",
                                    command=self.input_name)
            book_button.pack(pady=10)
        # Configuring grid rows and columns for an even spacing and distribution
        for i in range(row + 1):
            booking_frame.grid_rowconfigure(i, weight=1)
        for j in range(max_columns):
            booking_frame.grid_columnconfigure(j, weight=1)

    def input_name(self):
        # Creating the booking menu to grab user details
        self.booking_window.destroy()
        newWindow = CTkToplevel(self.master)
        newWindow.title("Booking")
        newWindow.geometry("1059x260")
        newWindow.attributes('-topmost', True)
        set_appearance_mode("Light")
        # Title for the booking form
        title_label = CTkLabel(newWindow, text="Make A Booking", font=("Arial", 28, "bold"))
        title_label.grid(row=0, column=0, columnspan=4, pady=20)
        # Field for full name
        name_label = CTkLabel(newWindow, text="Enter your full name:", font=("Arial Bold", 14))
        name_label.grid(row=1, column=0, padx=20, pady=10, sticky="w")
        name_entry = CTkEntry(newWindow, width=250)
        name_entry.grid(row=1, column=1, padx=10, pady=10)
        # Field for email
        email_label = CTkLabel(newWindow, text="Enter your email:", font=("Arial Bold", 14))
        email_label.grid(row=1, column=2, padx=20, pady=10, sticky="w")
        email_entry = CTkEntry(newWindow, width=250)
        email_entry.grid(row=1, column=3, padx=10, pady=10)
        # Field for phone number
        phone_label = CTkLabel(newWindow, text="Enter your phone number:", font=("Arial Bold", 14))
        phone_label.grid(row=2, column=0, padx=20, pady=10, sticky="w")
        phone_entry = CTkEntry(newWindow, width=250)
        phone_entry.grid(row=2, column=1, padx=10, pady=10)
        # Field for date of birth
        dob_label = CTkLabel(newWindow, text="Enter your date of birth:", font=("Arial Bold", 14))
        dob_label.grid(row=2, column=2, padx=20, pady=10, sticky="w")
        dob_entry = CTkEntry(newWindow, width=250)
        dob_entry.grid(row=2, column=3, padx=10, pady=10)
        # Function to save user details and proceed to the next step
        def saving_user_details():
            users_fullname = name_entry.get().lower()
            users_fullnameCasing = ' '.join(word.capitalize() for word in users_fullname.split())
            users_dateofbirth = dob_entry.get()
            users_email = email_entry.get()
            users_phone = phone_entry.get()
            booking_reference = generate_booking_reference()
            if not (users_fullname and users_dateofbirth and users_email and users_phone):
                print("Error: All fields must be filled.")
                return
            newWindow.destroy()
            self.open_ready_window(users_fullname, users_email, users_phone, users_dateofbirth, booking_reference, users_fullnameCasing)
        # Continue button to submit the form
        continue_button = CTkButton(newWindow, text="Continue", width=135, height=37,
                                    corner_radius=14,
                                    font=("Arial Bold", 16, "bold"),
                                    fg_color="#FF5A5F",
                                    text_color="white",
                                    command=saving_user_details)
        continue_button.grid(row=3, column=0, columnspan=4, pady=30)

    def show_terms_and_conditions(self):
        # Displaying the usage terms and conditions in a new window
        termsWindow = CTkToplevel(self.master)
        termsWindow.title("Guide")
        termsWindow.geometry("850x150")
        set_appearance_mode("Light")
        termsWindow.attributes('-topmost', True)
        terms_label = CTkLabel(termsWindow,
                               text="1. Once the webcam opens, position your face such that it occupies the entire screen.\n"
                                    "2. Press SPACE to capture a photo. You can capture as many photos as you want.\n"
                                    "3. Press ESC when you are done capturing photos.\n"
                                    "4. Ensure good frontal lighting and that your face is unobstructed by glasses or hair.",
                               font=("Arial", 15), wraplength=830, justify="left")
        terms_label.pack(pady=20)

    def open_ready_window(self, model_name, users_email, users_phone, users_dateofbirth, booking_reference, users_fullnameCasing):
        # Display the 'Proper Usage' window with usage terms and option to open the webcam
        readyWindow = CTkToplevel(self.master)
        readyWindow.title("Proper Usage")
        readyWindow.geometry("300x200")
        set_appearance_mode("Light")
        terms_button = CTkButton(readyWindow, text="Usage Terms", command=self.show_terms_and_conditions,
                                 corner_radius=14, border_color="#000000", width=115, height=35,
                                 font=("Arial", 16, "bold"), fg_color="#FF5A5F", text_color="white")
        terms_button.pack(pady=30)
        def startWebcam():
            readyWindow.destroy()
            self.process_face_capture(model_name, users_email, users_phone, users_dateofbirth, booking_reference, users_fullnameCasing)
        ready_button = CTkButton(readyWindow, text="Open Webcam", border_color="#000000",
                                 command=startWebcam, corner_radius=14, width=115, height=35,
                                 font=("Arial", 16, "bold"), fg_color="#FF5A5F", text_color="white")
        ready_button.pack(pady=20)

    def process_face_capture(self, model_name, users_email, users_phone, users_dateofbirth, booking_reference, users_fullnameCasing):
        # Capturing images from the webcam and processing them to calculate an average face embedding
        img_paths = open_webcam_multi(model_name)
        if not img_paths:
            print("No images captured.")
            return
        model_file = "mobilenetv2_embedding_model.h5"
        if not os.path.exists(model_file):
            print("Error: Trained model not found.")
            return
        model = tf.keras.models.load_model(model_file, custom_objects={'mse': tf.keras.losses.MeanSquaredError()})
        print("Loaded model from", model_file)
        embeddings = []
        # Processing each captured image to extract face embeddings
        for path in img_paths:
            processed = preprocess_image(path, target_size=(224, 224))
            if processed is None:
                print("Error processing image:", path)
                continue
            new_embedding = model.predict(processed)[0]
            embeddings.append(new_embedding)
        if len(embeddings) == 0:
            print("No valid embeddings extracted from captured images.")
            return
        avg_embedding = np.mean(embeddings, axis=0)
        print("Computed average face embedding from", len(embeddings), "frames.")
        embedding_blob = pickle.dumps(avg_embedding)
        try:
            conn = sqlite3.connect("bookings.db")
            cursor = conn.cursor()
            # Inserting booking details along with the calculated face embedding into the database
            cursor.execute('''
                        INSERT INTO bookings (name, email, phone, dob, booking_reference, face_embedding)
                        VALUES (?, ?, ?, ?, ?, ?)
                  ''', (model_name, users_email, users_phone, users_dateofbirth, booking_reference, embedding_blob))
            conn.commit()
            conn.close()
            print("Booking saved with average face embedding.")
        except sqlite3.IntegrityError:
            print("Error: Booking reference must be unique.")
            return
        except Exception as e:
            print(f"Error while processing booking: {e}")
            return
        send_booking_email(users_email, model_name, booking_reference, users_fullnameCasing)
        # Displaying the confirmation window that the booking was successful
        confirm = CTkToplevel(self.master)
        confirm.title("Confirmation")
        confirm.geometry("450x150")
        label = CTkLabel(confirm, text="Booking saved successfully!", font=("Arial Bold", 16))
        label.pack(pady=20)
        ok_button = CTkButton(confirm, text="OK", command=confirm.destroy,
                              corner_radius=14, width=100, height=35,
                              font=("Arial Bold", 14), fg_color="#FF5A5F", text_color="white")
        ok_button.pack(pady=10)

# Initialising the booking process from the main program
def makeBooking(master):
    Booking(master)
