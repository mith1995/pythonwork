import smtplib
import os
from email.message import EmailMessage

# 1. Define configuration setting
SMTP_SERVER = "live.smtp.mailtrap.io"
SMTP_PORT = 587

# Retrieve credentials securely via environment variables
SENDER_EMAIL = 'smtp@mailtrap.io'
SENDER_PASSWORD = '23f6db88cd4c8c98c89f2c5902d487d3'
RECEIVER_EMAIL = 'mithleshpallearning@gmail.com'

# 2. Build the email framework
msg = EmailMessage()
msg['subject'] = "Email Setup"
msg['from'] = SENDER_EMAIL
msg['to'] = RECEIVER_EMAIL
msg.set_content("Hello! This email was configured and sent automatically using Python.")

# 3. Establish connection and send email
try:
    # Initialize the SMTP connection
    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)
    print("Email Sent Successfully")
except Exception as e:
    print(f"Failed to send email. Error: {e}")