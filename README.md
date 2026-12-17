# TaleemBridge V2

Urdu-first adult education guidance MVP built with Streamlit. V2 separates deterministic educational rules from the UI and optional AI explanation.

## What changed in V2

- The app works without a Groq API key; approved pathway information, the first-year plan, and the supplied centre directory remain available.
- There is no misleading login step and no mobile number is collected for an unimplemented callback workflow.
- Learners must intentionally select both their current education level and their goal.
- Goal assessment distinguishes supported routes from goals for which the supplied source data is incomplete. It does not invent vocational providers, fees, or admissions routes.
- The first-year plan uses the supplied pathway durations and explicitly avoids promising qualification completion.
- Learner answers, AI explanation, and question history persist across Streamlit reruns in the active session.
- The directory is filtered by city. For other cities, the app explains that the listed centres are only in Rawalpindi/Islamabad.
- Centre contact links open the phone dialler. The facilitator link opens WhatsApp. The app does not claim to record requests.
- AI has separate, optional consent. The AI request does not include the learner's phone number, selected barriers, or city.
- Privacy wording explains session-state limitations and external AI processing.
- Reset requires confirmation.

## Project files

```text
taleembridge_v2/
├── taleembridge_app.py
├── taleembridge_logic.py
├── requirements.txt
├── README.md
└── tests/
    └── test_logic.py
```

## Run locally (Windows PowerShell)

```powershell
cd path\to\taleembridge_v2
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run taleembridge_app.py
```

## Configure Groq (optional)

Create `.streamlit/secrets.toml`:

```toml
GROQ_API_KEY = "your_actual_key_here"
```

Do not commit `secrets.toml` to Git. On Streamlit Community Cloud, add `GROQ_API_KEY` in the app's Secrets settings instead. The default model is `openai/gpt-oss-20b`; optionally set `GROQ_MODEL` as an environment variable if the deployment uses another compatible model.

Without the key, the deterministic guidance still works and the AI section explains that AI is unavailable.

## Add the logo (optional)

Place one of these files in `static/` or in the project root:

- `logo.png`
- `logo.jpg`
- `logo.jpeg`
- `logo.webp`

If no image is present, the app displays its embedded SVG fallback.

## Run deterministic logic tests

The logic tests do not require Streamlit or Groq:

```powershell
python -m unittest discover -s tests -v
```

## Important deployment and governance notes

1. **Review centre records before public launch.** The two centre entries and their last-verified dates were carried over exactly from the supplied MVP. V2 does not independently verify them. Confirm each phone number, location, eligibility, fees, hours, women-friendly arrangements, and date with the centre owner.
2. **No database is included.** Learner information lives in Streamlit Session State for the active WebSocket session. It can be lost on reload/disconnect and is not a longitudinal learner record. A production learner-management system requires a properly secured database, access controls, retention policy, and deletion process.
3. **AI is optional and not authoritative.** A separate checkbox is required before sending the selected education level, goal, approved context, and free-text question to Groq. Do not ask learners to enter identity numbers, phone numbers, addresses, or sensitive personal details in AI questions. Resetting the app session does not erase data already transmitted to an external provider.
4. **No contact-request backend exists.** Phone/WhatsApp links open external apps. They do not record a request in TaleemBridge or notify staff automatically.
5. **Educational validity needs expert sign-off.** The pathway data has been preserved from the original code. Have the relevant education/NFE authority or qualified programme lead approve pathway sequencing, equivalence, eligibility, and durations before using this for formal counselling.
6. **Accessibility testing is still required.** Test with actual adult learners, low-end Android devices, screen readers, keyboard-only navigation, slow connections, and different Urdu font availability. The CSS improves the presentation but does not replace usability testing.

## Current scope and limitations

- This is an MVP, not a verified national education directory.
- No learner login, database, admin portal, analytics, SMS, automatic callback, location GPS, or centre booking is implemented.
- It does not guarantee that third-party centre information or model-generated explanations are current or correct.
