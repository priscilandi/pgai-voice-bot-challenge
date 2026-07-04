"""
Simple conversation engine for testing patient responses.

This file simulates a conversation between a healthcare office
and our AI patient before we connect the system to Twilio.
"""


class Conversation:
    """
    Stores the messages exchanged during a conversation.

    This helps the AI remember what has already been said.
    """

    def __init__(self, patient):
        # Store the patient object for this conversation
        self.patient = patient

        # Store the full conversation history
        self.messages = []

    def add_office_message(self, message):
        """
        Add something the healthcare office says.
        """

        self.messages.append({
            "role": "office",
            "content": message
        })

    def add_patient_message(self, message):
        """
        Add something the patient says.
        """

        self.messages.append({
            "role": "patient",
            "content": message
        })

    def build_conversation_prompt(self):
        """
        Build a prompt that includes the patient's identity
        and the conversation so far.
        """

        conversation_text = ""

        for message in self.messages:
            conversation_text += f'{message["role"].title()}: {message["content"]}\n'

        return f"""
You are acting as this patient during a phone call with a healthcare office.

Patient name: {self.patient.name}
Age: {self.patient.age}
Goal: {self.patient.goal}
Background: {self.patient.background}
Personality: {self.patient.personality}

Conversation so far:
{conversation_text}

Write ONLY the patient's next response.

Guidelines:

- Stay in character.

- Answer only what the receptionist asked.

- Do not repeat information unless it is relevant.

- Keep responses conversational.

- Do not introduce yourself again unless asked.

- If you do not know something, say so naturally.

- Never mention that you are an AI.

- Keep responses under 3 sentences.
"""

    def respond(self, office_message, llm_service):
        """
        Handle one turn of the conversation.

        This method:
        1. Saves the receptionist's message.
        2. Builds the prompt.
        3. Sends the prompt to OpenAI.
        4. Saves the patient's response.
        5. Returns the patient's response.
        """

        # Save the receptionist's message
        self.add_office_message(office_message)

        # Build a prompt containing the patient information
        # and the conversation history
        prompt = self.build_conversation_prompt()

        # Ask the LLM service for the patient's next response
        patient_response = llm_service.generate_response(prompt)

        # Save the patient's response
        self.add_patient_message(patient_response)

        return patient_response