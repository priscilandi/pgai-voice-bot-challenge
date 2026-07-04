"""
LLM service for the Pretty Good AI challenge.

This file contains the code that talks to the AI model.
Keeping OpenAI-specific logic here makes the rest of the project cleaner.
"""


class LLMService:
    """
    Small wrapper around an LLM client.

    The rest of the app can ask this service for a response without needing
    to know the details of the OpenAI API.
    """

    def __init__(self, client, model="gpt-5.5"):
        # Store the OpenAI client so we can reuse it for all AI requests
        self.client = client

        # Store the model name in one place so it is easy to change later
        self.model = model

    def generate_response(self, prompt):
        """
        Send a prompt to the AI model and return only the generated text.

        If the API call fails, return a safe fallback message instead of
        crashing the whole application.
        """

        try:
            # Send the prompt to OpenAI
            response = self.client.responses.create(
                model=self.model,
                input=prompt
            )

            # Return only the text instead of the full response object
            return response.output_text

        except Exception as error:
            # Print the error so we can debug what happened
            print(f"LLM error: {error}")

            # Return a safe fallback response so the conversation can continue
            return "I'm sorry, could you repeat that?"
