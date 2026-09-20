from dotenv import load_dotenv
import os
from openai import OpenAI
from scenarios import PATIENT_SCENARIOS
from conversation import Conversation
from transcript_writer import save_transcript
from llm_service import LLMService
import random

def main():
    """Run the terminal version of the AI Patient Simulator."""
    load_dotenv()

    openai_key = os.getenv("OPENAI_API_KEY")
    if not openai_key:
        raise RuntimeError("OPENAI_API_KEY is not set. Add it to your .env file.")

    client = OpenAI(api_key=openai_key)

    # Create a service that handles all communication with the AI model.
    llm_service = LLMService(client)

    # Select a patient scenario for this simulation.
    scenario = random.choice(PATIENT_SCENARIOS)
    conversation = Conversation(scenario)

    print("\n==============================")
    print(" AI Patient Simulator")
    print("==============================")
    print("Type 'exit' at any time to end the conversation.\n")
    print(f"Today's patient: {scenario.name} ({scenario.age} years old)")
    print(f"Reason for calling: {scenario.goal}\n")

    while True:
        # Wait for the receptionist to type something.
        office_message = input("Receptionist: ").strip()

        # Do not send an empty message to OpenAI.
        if not office_message:
            continue

        if office_message.lower() == "exit":
            break

        patient_response = conversation.respond(office_message, llm_service)
        print(f"\n{scenario.name}: {patient_response}\n")

    transcript_path = save_transcript(conversation)
    print(f"Transcript saved to {transcript_path}")


if __name__ == "__main__":
    main()
