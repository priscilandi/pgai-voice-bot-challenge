import random

from conversation import Conversation
from scenarios import PATIENT_SCENARIOS


class ConversationManager:
    """Manage active phone-call conversations."""

    def __init__(self):
        self.active_conversations = {}

    def get_or_create(self, call_sid):
        """Return an existing conversation or create a new one."""
        if call_sid not in self.active_conversations:
            patient = random.choice(PATIENT_SCENARIOS)
            self.active_conversations[call_sid] = Conversation(patient)

        return self.active_conversations[call_sid]

    def get(self, call_sid):
        """Return a conversation if it exists."""
        return self.active_conversations.get(call_sid)

    def remove(self, call_sid):
        """Remove and return a finished conversation."""
        return self.active_conversations.pop(call_sid, None)