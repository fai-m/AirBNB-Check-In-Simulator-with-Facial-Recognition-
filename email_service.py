import smtplib, ssl
# Used for email transmission
from email.mime.text import MIMEText
# Used to create the plaintext email content
from email.mime.multipart import MIMEMultipart
# Used to build the email

# Sending the confirmation email (with reference) after the booking details are saved.
def send_booking_email(receiver_email, user_fullname, booking_reference, user_fullname_casing):
    # Setting up SMTP server parameters and sender credentials
    port = 465
    smtp_server = "smtp.gmail.com"
    sender_email = "facerecognitionsolutions@gmail.com"
    password = "znxw rvgd hkrz jbxl"

    # Constructing the email subject and body using the booking reference and user details
    subject = f"Booking Confirmation: {booking_reference}"
    message_body = f"""\ 
Hi {user_fullname_casing},

Thank you for making your booking AirBNB. Your booking reference is: {booking_reference}
Please keep this number as you will need it when checking in.

Kind Regards,
AirBNB Booking System"""

    # Creating the email message and setting its headers
    message = MIMEMultipart()
    message["Subject"] = subject
    message["From"] = sender_email
    message["To"] = receiver_email
    # Attaching the plain text message body to the email
    message.attach(MIMEText(message_body, "plain"))

    # Creating a secure SSL context for the SMTP connection
    context = ssl.create_default_context()
    try:
        # Establishing a secure connection to the SMTP server and sending the email
        with smtplib.SMTP_SSL(smtp_server, port, context=context) as server:
            server.login(sender_email, password)
            server.sendmail(sender_email, receiver_email, message.as_string())
        # Logging success message after email is sent successfully
        print("Booking saved, email sent successfully.")
    except Exception as e:
        # Logging error message if an exception occurs during email sending
        print(f"Error sending email: {e}")
