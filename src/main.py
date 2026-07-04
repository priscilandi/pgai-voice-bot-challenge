from dotenv import load_dotenv
import os
from openai import OpenAI
from scenarios import PATIENT_SCENARIOS
from conversation import Conversation
from transcript_writer import save_transcript
from llm_service import LLMService
import random

load_dotenv()

openai_key = os.getenv("OPENAI_API_KEY") # Read the OpenAI API key from the environment
client = OpenAI(api_key=openai_key)

# Create a service that handles all communication with the AI model
llm_service = LLMService(client)

scenario = random.choice(PATIENT_SCENARIOS) # Select the first patient scenario from the list


# Verify our API key was loaded correctly
print("OpenAI key loaded:", openai_key is not None)

# Create a new conversation for this patient
conversation = Conversation(scenario)

# ---------------------------------------------------------
# Interactive conversation loop
# You play the receptionist.
# Angela (the AI patient) responds.
# Type "exit" to end the conversation.
# ---------------------------------------------------------

print("\n==============================")
print(" AI Patient Simulator")
print("==============================")
print("Type 'exit' at any time to end the conversation.\n")

# Show which patient was selected for this simulation.
# This is useful while testing multiple scenarios.
print(f"Today's patient: {scenario.name} ({scenario.age} years old)")
print(f"Reason for calling: {scenario.goal}\n")

while True:

    # Wait for the receptionist to type something
    office_message = input("Receptionist: ").strip()

    # If the receptionist presses Enter without typing anything,
    # do not send an empty message to OpenAI
    if not office_message:
        continue

    # End the conversation if requested
    if office_message.lower() == "exit":
        break

    # Ask the Conversation object to handle the full response flow:
    # save the office message, build the prompt, call OpenAI,
    # save Angela's response, and return it.
    patient_response = conversation.respond(office_message, llm_service)

    # Display the patient's response
    print(f"\nAngela: {patient_response}\n")

#save the full conversation transcript to a text file.

transcript_path = save_transcript(conversation) # Save the conversation transcript
print(f"Transcript saved to {transcript_path}")
