"""
This Flask application receives HTTP requests from Twilio and responds
with TwiML. It runs a two-way phone conversation where our AI patient
speaks, listens to the healthcare agent, and responds using OpenAI.
"""

from flask import Flask, request
from openai import OpenAI
from twilio.twiml.voice_response import VoiceResponse, Gather

from llm_service import LLMService
from transcript_writer import save_transcript
from config import OPENAI_API_KEY, TWILIO_VOICE, PORT, DEBUG
from conversation_manager import ConversationManager


# Create the OpenAI client and LLM service using application configuration.
openai_client = OpenAI(api_key=OPENAI_API_KEY)
llm_service = LLMService(openai_client)

# Manage active conversations by Twilio CallSid.
conversation_manager = ConversationManager()

# Create the Flask application
app = Flask(__name__)


@app.route("/voice", methods=["POST"])
def voice():
    """
    Start the phone conversation.

    Twilio calls this endpoint when the outbound call connects.
    """

    call_sid = request.form.get("CallSid", "unknown_call")
    conversation = conversation_manager.get_or_create(call_sid)

    response = VoiceResponse()

    # Simulate the healthcare office greeting the patient.
    # This first message helps the simulated patient begin naturally.
    office_message = "Hi, thank you for calling. How can I help you today?"
    try:
        patient_response = conversation.respond(office_message, llm_service)
    except Exception as error:
        print(f"Error generating first patient response: {error}")
        patient_response = "Hello, I would like to schedule an appointment."

    response.say(patient_response, voice=TWILIO_VOICE)

    # After the patient speaks, listen to the other side of the call.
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
    Handle what the healthcare agent says, then generate the patient's response.
    """

    call_sid = request.form.get("CallSid", "unknown_call")
    office_message = request.form.get("SpeechResult", "").strip()

    conversation = conversation_manager.get_or_create(call_sid)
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

    response.say(patient_response, voice=TWILIO_VOICE)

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

    gather.say("Sorry, could you repeat that?", voice=TWILIO_VOICE)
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

    if call_status_value == "completed":
        conversation = conversation_manager.remove(call_sid)

        if conversation is not None:
            transcript_path = save_transcript(conversation)
            print(f"Saved transcript: {transcript_path}")

    return "OK"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT, debug=DEBUG)