"""REST routes for the Safe Practice Sandbox (Mock UPI & Welfare Form)."""

import re
from flask import Blueprint, current_app, jsonify, request

sandbox_bp = Blueprint("sandbox", __name__)

DUMMY_UPI_DIRECTORY = {
    "ramesh-kirana@upi": "Ramesh Kirana Store",
    "shopkeeper@okaxis": "Raju Kirana & General Store",
    "ramu.dairy@oksbi": "Ramu Village Dairy Booth",
    "csc.seva@okicici": "Gram Panchayat Digital Seva",
}

SANDBOX_MESSAGES = {
    "en": {
        "upi_invalid": "Please enter a valid dummy UPI ID format like ramesh-kirana@upi.",
        "amount_invalid": "Please enter a practice amount between Rs. 1 and Rs. 10,000.",
        "pin_invalid": "Please enter a 4-digit practice PIN (e.g., 1234 — never use your real bank PIN).",
        "upi_success": "Payment Successful! You verified '{name}' before safely paying Rs. {amount} in demo mode.",
        "trap_passed": "Excellent! You spotted the trap and clicked REJECT. You never enter your UPI PIN to receive cashback or prize money.",
        "trap_failed": "Watch out! Entering your UPI PIN on a cashback/collect request actually SENDS money out of your account instead of receiving it.",
        "welfare_success": "Practice form validated cleanly! Always keep your Application Reference ID and verify the site ends in .gov.in.",
        "welfare_missing": "Please complete all required dummy citizen fields properly.",
        "welfare_pin_warning": "Good catch: never enter an ATM PIN or CVV inside a welfare portal.",
    },
    "te": {
        "upi_invalid": "దయచేసి ramesh-kirana@upi వంటి సరైన నమూనా ఐడీ నమోదు చేయండి.",
        "amount_invalid": "రూ. 1 నుండి రూ. 10,000 మధ్య ప్రాక్టీస్ మొత్తం ఎంటర్ చేయండి.",
        "pin_invalid": "4 అంకెల నమూనా పిన్ (ఉదా: 1234) ఎంటర్ చేయండి — అసలు బ్యాంక్ పిన్ వాడకండి.",
        "upi_success": "చెల్లింపు విజయవంతమైంది! మీరు '{name}' పేరును సరిచూసుకుని రూ. {amount} సురక్షితంగా డెమో ప్రాక్టీస్ చేశారు.",
        "trap_passed": "అద్భుతం! మీరు మోసాన్ని గుర్తించి తిరస్కరించారు. క్యాష్‌బ్యాక్ లేదా బహుమతి పొందడానికి ఎప్పుడూ పిన్ అవసరం లేదు.",
        "trap_failed": "జాగ్రత్త! క్యాష్‌బ్యాక్ పేరుతో వచ్చే అభ్యర్థనలో పిన్ ఎంటర్ చేస్తే మీ ఖాతాలో నుండి డబ్బు కట్ అవుతుంది.",
        "welfare_success": "ప్రాక్టీస్ దరఖాస్తు విజయవంతమైంది! ఎల్లప్పుడూ అప్లికేషన్ సంఖ్య భద్రపరుచుకుని వెబ్‌సైట్ చివర .gov.in ఉందో చూడండి.",
        "welfare_missing": "దయచేసి అన్ని నమూనా పౌర వివరాలను సరిగ్గా నింపండి.",
        "welfare_pin_warning": "మంచి అలవాటు: సంక్షేమ ఫారంలో ఎప్పుడూ ATM పిన్ లేదా రహస్య సంఖ్యలు ఇవ్వకండి.",
    },
    "hi": {
        "upi_invalid": "कृपया ramesh-kirana@upi जैसा सही डेमो आईडी दर्ज करें।",
        "amount_invalid": "कृपया ₹1 से ₹10,000 के बीच की अभ्यास राशि दर्ज करें।",
        "pin_invalid": "4 अंकों का डेमो पिन (जैसे 1234) डालें — कभी अपना असली बैंक पिन न डालें।",
        "upi_success": "भुगतान सफल! आपने '{name}' का नाम जांचकर ₹{amount} का सुरक्षित अभ्यास भुगतान किया।",
        "trap_passed": "बहुत बढ़िया! आपने जाल पहचान लिया और मना कर दिया। कैशबैक या इनाम पाने के लिए कभी पिन नहीं डाला जाता।",
        "trap_failed": "सावधान! कैशबैक या पैसे आने के नाम पर पिन डालने से आपके खाते से पैसे कट जाते हैं, मिलते नहीं हैं।",
        "welfare_success": "अभ्यास फॉर्म सही से सत्यापित हो गया! हमेशा रसीद नंबर संभाल कर रखें और .gov.in वेबसाइट जांचें।",
        "welfare_missing": "कृपया सभी डेमो नागरिक विवरण सही तरीके से भरें।",
        "welfare_pin_warning": "अच्छी बात: सरकारी योजना फॉर्म में कभी ATM पिन या कार्ड के पीछे का कोड न डालें।",
    },
}


@sandbox_bp.post("/sandbox/upi-check")
def check_upi_practice():
    data = request.get_json(silent=True) or {}
    session_id = (data.get("session_id") or "default-user").strip()
    lang = (data.get("language") or "en").lower()
    if lang not in SANDBOX_MESSAGES:
        lang = "en"
    copy = SANDBOX_MESSAGES[lang]
    mode = data.get("mode", "pay")  # 'pay' or 'cashback_trap'
    repo = current_app.config["REPO"]

    if mode == "cashback_trap":
        choice = (data.get("choice") or "").lower()  # 'reject' (safe) vs 'enter_pin' (trap)
        passed = choice == "reject"
        scenario_key = data.get("scenario_key") or "upi_cashback_trap"
        repo.record_sandbox_attempt(session_id, "upi", scenario_key, passed)
        return jsonify(
            {
                "passed": passed,
                "message": copy["trap_passed"] if passed else copy["trap_failed"],
                "summary": repo.get_progress_summary(session_id),
            }
        )

    upi_id = (data.get("upi_id") or "").strip().lower()
    pin = (data.get("pin") or "").strip()
    try:
        amount = float(data.get("amount", 0))
    except (TypeError, ValueError):
        amount = 0

    if not re.match(r"^[a-z0-9._-]+@[a-z]{2,}$", upi_id):
        return jsonify({"passed": False, "message": copy["upi_invalid"]}), 400

    if amount <= 0 or amount > 10000:
        return jsonify({"passed": False, "message": copy["amount_invalid"]}), 400

    if pin and not re.match(r"^\d{4,6}$", pin):
        return jsonify({"passed": False, "message": copy["pin_invalid"]}), 400

    recipient_name = DUMMY_UPI_DIRECTORY.get(upi_id, "Verified Practice Merchant (Demo)")
    repo.record_sandbox_attempt(session_id, "upi", "upi_safe_payment", True)
    return jsonify(
        {
            "passed": True,
            "recipient_name": recipient_name,
            "upi_id": upi_id,
            "amount": amount,
            "txn_id": "DEMO-TXN-2026-4918",
            "message": copy["upi_success"].format(
                name=recipient_name,
                amount=int(amount) if amount.is_integer() else amount,
            ),
            "summary": repo.get_progress_summary(session_id),
        }
    )


@sandbox_bp.post("/sandbox/welfare-submit")
def submit_welfare_practice():
    data = request.get_json(silent=True) or {}
    session_id = (data.get("session_id") or "default-user").strip()
    lang = (data.get("language") or "en").lower()
    if lang not in SANDBOX_MESSAGES:
        lang = "en"
    copy = SANDBOX_MESSAGES[lang]

    full_name = (data.get("full_name") or "").strip()
    village = (data.get("village") or "").strip()
    ration_id = (data.get("ration_id") or "").strip()
    ifsc = (data.get("ifsc") or "").strip().upper()
    scheme = (data.get("scheme") or "").strip()

    errors = {}
    if len(full_name) < 3:
        errors["full_name"] = "Enter dummy applicant name (min 3 characters)."
    if len(village) < 2:
        errors["village"] = "Enter a practice village or mandal name."
    if not re.match(r"^DEMO-[A-Z0-9]{4,10}$", ration_id.upper()):
        errors["ration_id"] = "Use dummy ID format like DEMO-RC1042 (never enter a real ID)."
    if not re.match(r"^[A-Z]{4}0[A-Z0-9]{6}$", ifsc):
        errors["ifsc"] = "Use 11-character IFSC format like SBIN0001234."
    if not scheme:
        errors["scheme"] = "Select a practice scheme."

    repo = current_app.config["REPO"]
    if errors:
        repo.record_sandbox_attempt(session_id, "welfare", "welfare_form_demo", False)
        return jsonify({"passed": False, "message": copy["welfare_missing"], "errors": errors}), 400

    repo.record_sandbox_attempt(session_id, "welfare", "welfare_form_demo", True)
    return jsonify(
        {
            "passed": True,
            "reference_id": "PRACTICE-GOV-2026-8419",
            "message": f"{copy['welfare_success']} ({copy['welfare_pin_warning']})",
            "summary": repo.get_progress_summary(session_id),
        }
    )
