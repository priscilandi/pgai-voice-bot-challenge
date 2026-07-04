"""Patient scenarios for the Pretty Good AI challenge."""

from patient import Patient

PATIENT_SCENARIOS = [
    Patient(
        name="Angela Cyrus",
        age=31,
        goal="schedule an appointment for ongoing headaches",
        background="Angela has had headaches for several months. No cause has been found. She stopped taking birth control six months ago.",
        personality="Polite and a little concerned.",
        scenario_type="appointment_scheduling",
        difficulty="medium",
    ),
    Patient(
        name="Robert Miller",
        age=58,
        goal="request a refill of blood pressure medication",
        background="Robert takes Lisinopril for high blood pressure and ran out yesterday.",
        personality="Calm and practical.",
        scenario_type="medication_refill",
        difficulty="easy",
    ),
    Patient(
        name="Emily Johnson",
        age=27,
        goal="ask whether she should schedule an appointment for a cough",
        background="Emily has had a dry cough for two weeks with no fever.",
        personality="Friendly and slightly worried.",
        scenario_type="symptom_question",
        difficulty="easy",
    ),
]