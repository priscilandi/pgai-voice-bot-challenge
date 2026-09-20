# AI Patient Voice Simulator

An AI-powered voice patient simulator for practicing realistic healthcare phone conversations.

The application places outbound phone calls using Twilio, simulates realistic patients with GPT-5.5, listens to the healthcare representative through speech recognition, generates contextual responses, and automatically saves complete conversation transcripts.

---

## Features

- 📞 Outbound phone calls with Twilio
- 🤖 AI-generated patient conversations using GPT-5.5
- 🎤 Speech-to-text using Twilio Speech Recognition
- 🧠 Conversation memory across multiple turns
- 👥 Multiple realistic healthcare patient scenarios
- 📝 Automatic transcript generation after each call
- 🌐 Flask webhook server for Twilio integration
- ⚙️ Modular architecture with reusable components

---

## Architecture

![Architecture](architecture.png)

### Call Flow

```mermaid
flowchart TD
    A[Twilio Caller] --> B[Twilio Voice API]
    B --> C[Flask Voice Server]

    C --> D[/voice]
    C --> E[/respond]

    D --> F[Conversation Engine]
    E --> F

    F --> G[LLM Service]
    G --> H[OpenAI GPT-5.5]

    F --> I[Transcript Writer]
    I --> J[Transcript Files]
```

---

## Project Structure

```text
src/
├── config.py                # Application configuration
├── conversation.py          # Conversation state and prompt building
├── conversation_manager.py  # Manages active call conversations
├── llm_service.py           # OpenAI API integration
├── main.py                  # Terminal simulator
├── patient.py               # Patient model
├── scenarios.py             # Patient scenarios
├── transcript_writer.py     # Transcript generation
├── twilio_caller.py         # Starts outbound calls
└── voice_server.py          # Flask/Twilio webhook server
```

---

## Tech Stack

- Python
- Flask
- Twilio Voice API
- OpenAI GPT-5.5
- ngrok
- python-dotenv

---

## How It Works

1. Python starts an outbound phone call through Twilio.
2. Twilio connects the call and requests instructions from the Flask webhook.
3. The Flask server selects a patient scenario and creates a conversation.
4. GPT-5.5 generates the patient's responses based on the conversation history.
5. Twilio converts the generated response to speech.
6. Twilio listens to the healthcare representative and sends the transcript back to Flask.
7. The cycle repeats until the call ends.
8. A transcript is automatically saved.

---

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd ai-patient-voice-simulator
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file:

```env
OPENAI_API_KEY=...
TWILIO_ACCOUNT_SID=...
TWILIO_AUTH_TOKEN=...
TWILIO_PHONE_NUMBER=...
TARGET_PHONE_NUMBER=...
NGROK_URL=...
```

### 4. Start the Flask server

```bash
python3 src/voice_server.py
```

### 5. Start ngrok

```bash
ngrok http 5001
```

### 6. Place a call

```bash
python3 src/twilio_caller.py
```

---

## Author

**Priscilla Landi**

Designed and developed by Priscilla Landi.
