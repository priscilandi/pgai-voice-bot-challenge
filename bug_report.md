

# Bug Report

This document summarizes issues discovered while developing and testing the AI Patient Voice Simulator.

---

## 1. Twilio Trial Account Prompt

**Severity:** Medium

**Description:**
Twilio trial accounts play a verification message before the call begins and require the recipient to press a key before the webhook executes.

**Impact:**
This interrupts the conversation flow and does not represent the production experience.

**Resolution:**
Use a paid Twilio account in production.

---

## 2. ngrok URL Changes Between Sessions

**Severity:** Medium

**Description:**
Every time ngrok restarts, it generates a new public URL. If the application still points to the previous URL, Twilio cannot reach the Flask webhook.

**Resolution:**
The project now reads `NGROK_URL` from the `.env` file, so only the environment variable needs updating.

---

## 3. Speech Recognition Timeouts

**Severity:** Low

**Description:**
If the healthcare representative pauses too long or speaks quietly, Twilio may not detect speech and triggers the fallback prompt.

**Resolution:**
The application redirects to a `no-input` route that politely asks the speaker to repeat their message.

---

## 4. LLM Error Handling

**Severity:** Low

**Description:**
Unexpected API or generation errors could previously terminate the call.

**Resolution:**
The voice server now catches exceptions and provides a safe fallback response so the conversation can continue.

---

## Future Improvements

- Detect natural end-of-call phrases and hang up automatically.
- Add automated conversation quality metrics.
- Deploy the Flask server instead of relying on ngrok.
- Reduce response latency by streaming model output.