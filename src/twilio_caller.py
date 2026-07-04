"""
Twilio caller for the Pretty Good AI challenge.

This file tests whether Python can use Twilio to place an outbound phone call.
This is the first Twilio milestone before we connect the AI patient logic.
"""

import os
from dotenv import load_dotenv
from twilio.rest import Client


# Load secrets from the .env file
load_dotenv()


# Read Twilio credentials and phone numbers from environment variables
# We keep these in .env so we never hardcode secrets in the code.
twilio_account_sid = os.getenv("TWILIO_ACCOUNT_SID")
twilio_auth_token = os.getenv("TWILIO_AUTH_TOKEN")
twilio_phone_number = os.getenv("TWILIO_PHONE_NUMBER")
target_phone_number = os.getenv("TARGET_PHONE_NUMBER")


# Create a Twilio client so Python can communicate with Twilio's API
client = Client(twilio_account_sid, twilio_auth_token)


 # Read the public ngrok URL from the environment.
 # This avoids editing the code every time ngrok generates a new URL.
ngrok_url = os.getenv("NGROK_URL")


call = client.calls.create(
    to=target_phone_number,
    from_=twilio_phone_number,
    url=f"{ngrok_url}/voice",
    record=True,

    # Ask Twilio to notify our Flask server when the call is completed.
    # This lets voice_server.py save the transcript automatically.
    status_callback=f"{ngrok_url}/call-status",
    status_callback_event=["completed"],
    status_callback_method="POST"
)


print("Call started successfully.")
print(f"Call SID: {call.sid}")
print(f"Call status: {call.status}")
