

"""
Transcript writer for the Pretty Good AI challenge.

This file contains helper functions for saving conversation history
into transcript files. Keeping this logic here makes main.py cleaner.
"""

from datetime import datetime


def save_transcript(conversation, output_folder="transcripts"):
    """
    Save the full conversation history to a timestamped transcript file.

    Args:
        conversation: A Conversation object that contains the message history.
        output_folder: The folder where transcript files should be saved.

    Returns:
        The path of the transcript file that was created.
    """

    # Create a timestamp so every transcript gets a unique filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # Build the full transcript file path
    transcript_path = f"{output_folder}/test_conversation_{timestamp}.txt"

    # Open the transcript file in write mode and include useful metadata
    with open(transcript_path, "w") as file:
        patient = conversation.patient

        file.write("Pretty Good AI Voice Bot Challenge\n")
        file.write("=" * 60 + "\n")
        file.write(f"Patient Name : {patient.name}\n")
        file.write(f"Age          : {patient.age}\n")
        file.write(f"Goal         : {patient.goal}\n")
        file.write(f"Scenario     : {getattr(patient, 'scenario_type', 'general')}\n")
        file.write(f"Difficulty   : {getattr(patient, 'difficulty', 'medium')}\n")
        file.write(f"Generated At : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        file.write("=" * 60 + "\n\n")
        file.write("Conversation\n")
        file.write("-" * 60 + "\n\n")

        for message in conversation.messages:
            if message["role"].lower() == "office":
                role = "🏥 Office"
            elif message["role"].lower() == "patient":
                role = "🤖 Patient"
            else:
                role = message["role"].title()

            file.write(f"{role}:\n")
            file.write(f"{message['content']}\n\n")

    # Return the path so main.py can print it or use it later
    return transcript_path