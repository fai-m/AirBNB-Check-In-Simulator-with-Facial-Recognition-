from customtkinter import *

# Importing the needed subroutines from the other scripts
from booking import makeBooking
from checkin import checkIn
from database_system import initialise_database


# Building the main program's GUI

def create_homescreen(app):
    title_label = CTkLabel(app, text="AirBNB Booking System", font=("Arial", 40, "bold"), text_color="#332f2e")
    title_label.place(relx=0.44, rely=0.2, anchor="center")
    button_make_booking = CTkButton(master=app, text="Make a Booking", corner_radius=13,
                               fg_color="#FF5A5F", text_color="white", font=("Arial Bold", 16),
                               width=180, height=45, command=lambda: makeBooking(app))
    button_make_booking.place(relx=0.20, rely=0.6, anchor="center", y=-40)
    button_check_in = CTkButton(master=app, text="Check-In", corner_radius=13,
                           fg_color="#FF5A5F", text_color="white", font=("Arial Bold", 16),
                           width=180, height=45, command=lambda: checkIn(app))
    button_check_in.place(relx=0.20, rely=0.55, anchor="center", y=40)

# Initialising the main program (running it after building it)

if __name__ == "__main__":
    app = CTk()
    app.title("AirBNB Booking System")
    app.geometry("600x265")
    set_appearance_mode("light")
    initialise_database()
    create_homescreen(app)
    app.mainloop()
