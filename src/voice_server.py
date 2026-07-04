"""
Voice server for the Pretty Good AI challenge.

This Flask application receives HTTP requests from Twilio and responds
with TwiML. It runs a two-way phone conversation where our AI patient
speaks, listens to the healthcare agent, and responds using OpenAI.
"""

import os
import random
from dotenv import load_dotenv
from flask import Flask, request
from openai import OpenAI
from twilio.twiml.voice_response import VoiceResponse, Gather

from conversation import Conversation
from scenarios import PATIENT_SCENARIOS
from llm_service import LLMService
from transcript_writer import save_transcript


# Load secrets from .env
load_dotenv()

# Create the OpenAI client and LLM service
openai_key = os.getenv("OPENAI_API_KEY")
openai_client = OpenAI(api_key=openai_key)
llm_service = LLMService(openai_client)

# Store active conversations by Twilio CallSid
# Each phone call gets its own conversation memory.
active_conversations = {}

# Create the Flask application
app = Flask(__name__)


def get_or_create_conversation(call_sid):
    """
    Get the conversation for this call, or create a new one.
    """

    if call_sid not in active_conversations:
        patient = random.choice(PATIENT_SCENARIOS)
        active_conversations[call_sid] = Conversation(patient)
        print("\n" + "=" * 60)
        print("NEW CALL STARTED")
        print(f"Patient: {patient.name}")
        print(f"Age: {patient.age}")
        print(f"Goal: {patient.goal}")
        print(f"Scenario type: {getattr(patient, 'scenario_type', 'general')}")
        print(f"Difficulty: {getattr(patient, 'difficulty', 'medium')}")
        print("=" * 60 + "\n")

    return active_conversations[call_sid]


@app.route("/voice", methods=["POST"])
def voice():
    """
    Start the phone conversation.

    Twilio calls this endpoint when the outbound call connects.
    """

    call_sid = request.form.get("CallSid", "unknown_call")
    conversation = get_or_create_conversation(call_sid)

    response = VoiceResponse()

    # Simulate the healthcare office greeting the patient.
    # In the real test call, this first message helps Angela begin naturally.
    office_message = "Hi, thank you for calling. How can I help you today?"
    try:
        patient_response = conversation.respond(office_message, llm_service)
    except Exception as error:
        print(f"Error generating first patient response: {error}")
        patient_response = "Hello, I would like to schedule an appointment."

    response.say(patient_response, voice="alice")

    # After Angela speaks, listen to the other side of the call.
    gather = Gather(
        input="speech",
        action="/respond",
        method="POST",
        speech_timeout="auto",
        timeout=5
    )
    response.append(gather)

    # If no speech is detected, ask again instead of ending immediately.
    response.redirect("/no-input")

    return str(response)


@app.route("/respond", methods=["POST"])
def respond():
    """
    Handle what the healthcare agent says, then generate Angela's response.
    """

    call_sid = request.form.get("CallSid", "unknown_call")
    office_message = request.form.get("SpeechResult", "").strip()

    conversation = get_or_create_conversation(call_sid)
    response = VoiceResponse()

    print(f"Office heard: {office_message}")

    if not office_message:
        response.redirect("/no-input")
        return str(response)

    try:
        patient_response = conversation.respond(office_message, llm_service)
    except Exception as error:
        print(f"Error generating patient response: {error}")
        patient_response = "I'm sorry, could you repeat that?"

    print(f"Patient response: {patient_response}")

    response.say(patient_response, voice="alice")

    # Keep listening for the next turn.
    gather = Gather(
        input="speech",
        action="/respond",
        method="POST",
        speech_timeout="auto",
        timeout=5
    )
    response.append(gather)

    response.redirect("/no-input")

    return str(response)


@app.route("/no-input", methods=["POST"])
def no_input():
    """
    Handle moments when Twilio does not detect speech.
    """

    response = VoiceResponse()

    gather = Gather(
        input="speech",
        action="/respond",
        method="POST",
        speech_timeout="auto",
        timeout=5
    )

    gather.say("Sorry, could you repeat that?", voice="alice")
    response.append(gather)

    return str(response)


@app.route("/call-status", methods=["POST"])
def call_status():
    """
    Save the transcript when the call is completed.
    """

    call_sid = request.form.get("CallSid", "unknown_call")
    call_status_value = request.form.get("CallStatus", "")

    print(f"Call {call_sid} status: {call_status_value}")

    if call_status_value == "completed" and call_sid in active_conversations:
        transcript_path = save_transcript(active_conversations[call_sid])
        print(f"Saved transcript: {transcript_path}")
        del active_conversations[call_sid]

    return "OK"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)