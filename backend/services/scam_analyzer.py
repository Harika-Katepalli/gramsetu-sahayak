"""Cyber Fraud & Scam Detector combining Gemini and natural multilingual rule-based analysis."""

import json
import logging
import re
from typing import Dict, List

from config import Config

logger = logging.getLogger(__name__)

# Natural spoken explanations, red flags, and action steps across English, Telugu, and Hindi
LOCALE_TEXT = {
    "en": {
        "verdict_high": "HIGH RISK - SCAM",
        "verdict_caution": "CAUTION",
        "verdict_safe": "LIKELY SAFE",
        "spoken_high": "Warning! High risk scam detected.",
        "spoken_caution": "Caution! This message looks suspicious.",
        "spoken_safe": "Likely safe. No common scam traps were detected.",
        "exp_high": "This message shows strong signs of an online scam designed to steal your money, PIN, or OTP.",
        "exp_caution": "This message contains suspicious claims or unknown links. Verify carefully before acting.",
        "exp_safe": "No common scam traps were found. It looks like a normal alert, though you should still avoid sharing OTPs or PINs.",
        "flags": {
            "upi_pin_receive": "Claims you must enter a UPI PIN or accept a request to RECEIVE cashback or prize money (this actually sends your money out).",
            "otp_request": "Asks you to share a one-time password, secret PIN, or private banking code.",
            "urgency_threat": "Creates fear or urgency, such as claiming your account will be blocked tonight.",
            "suspicious_link": "Contains an unverified or lookalike web link instead of an official government or bank website.",
            "upfront_fee": "Asks you to pay a small processing fee first to unlock a larger prize or government bonus.",
            "prize_lure": "Promises unexpected lottery winnings, bonus money, or free cashback rewards.",
            "safe_bank_alert": "Includes a masked account notice and standard 1930 helpline advisory without asking for your PIN, OTP, or shady links.",
        },
        "actions_high": [
            "Do NOT click any link, do NOT enter your UPI PIN, and do NOT share any OTP.",
            "Block and delete the message sender immediately.",
            "If you already shared a PIN or lost money, call India's Cyber Crime Helpline 1930 immediately.",
        ],
        "actions_caution": [
            "Do not click links inside the message.",
            "Open your official bank app or visit the official government website directly to check.",
            "If unsure, ask a trusted family member or call 1930 for guidance.",
        ],
        "actions_safe": [
            "Verify the transaction inside your official bank or payment app if needed.",
            "Never call unknown phone numbers inside random messages; call only 1930 or the number on your bank card.",
        ],
    },
    "te": {
        "verdict_high": "HIGH RISK - SCAM",
        "verdict_caution": "CAUTION",
        "verdict_safe": "LIKELY SAFE",
        "spoken_high": "హెచ్చరిక! ఇది అత్యంత ప్రమాదకరమైన మోసం.",
        "spoken_caution": "జాగ్రత్త! ఈ సందేశం అనుమానాస్పదంగా ఉంది.",
        "spoken_safe": "ఇది సురక్షితంగా కనిపిస్తోంది. సాధారణ మోసం లక్షణాలు లేవు.",
        "exp_high": "ఈ సందేశంలో మీ డబ్బు, రహస్య పిన్ లేదా ఒకసారి వచ్చే కోడ్ దొంగిలించే తీవ్రమైన మోసం లక్షణాలు ఉన్నాయి.",
        "exp_caution": "ఈ సందేశంలో అనుమానాస్పద లింక్ లేదా ఆఫర్ ఉంది. ఏ చర్య తీసుకునే ముందు జాగ్రత్తగా పరిశీలించండి.",
        "exp_safe": "ఈ సందేశంలో సాధారణ మోసం లక్షణాలు కనిపించలేదు. ఇది సాధారణ బ్యాంక్ సమాచారం లాగా ఉంది, అయినా మీ పిన్ ఎవరికీ చెప్పకండి.",
        "flags": {
            "upi_pin_receive": "బహుమతి లేదా క్యాష్‌బ్యాక్ పొందడానికి పిన్ నమోదు చేయాలని అడుగుతోంది. పిన్ ఇస్తే మీ ఖాతాలో నుండి డబ్బు పోతుంది.",
            "otp_request": "ఫోన్‌కు వచ్చే రహస్య కోడ్, బ్యాంకు పిన్ లేదా కార్డు వివరాలు చెప్పమని అడుగుతోంది.",
            "urgency_threat": "ఈ రాత్రి ఖాతా ఆగిపోతుందని లేదా ఈ రోజే చివరి తేదీ అని భయపెడుతూ తొందరపెడుతోంది.",
            "suspicious_link": "అధికారిక ప్రభుత్వ లేదా బ్యాంకు వెబ్‌సైట్ కాకుండా నకిలీ లేదా అనుమానాస్పద లింక్ ఉంది.",
            "upfront_fee": "పెద్ద మొత్తం లేదా ప్రభుత్వ బోనస్ రావాలంటే ముందుగా చిన్న ఫీజు కట్టాలని అడుగుతోంది.",
            "prize_lure": "ఊహించని లాటరీ, బోనస్ లేదా ఉచిత బహుమతి వస్తుందని ఆశ చూపుతోంది.",
            "safe_bank_alert": "పిన్ లేదా రహస్య కోడ్ అడగకుండా కేవలం ఖాతా లావాదేవీ సమాచారం మరియు 1930 సహాయ సంఖ్య మాత్రమే ఉంది.",
        },
        "actions_high": [
            "ఏ లింక్‌ను నొక్కకండి, పిన్ నమోదు చేయకండి, ఫోన్‌కు వచ్చే రహస్య సంఖ్యను ఎవరికీ చెప్పకండి.",
            "సందేశం పంపిన నంబర్‌ను వెంటనే నిరోధించి సందేశాన్ని తొలగించండి.",
            "పొరపాటున పిన్ చెప్పినా లేదా డబ్బు పోయినా వెంటనే భారత సైబర్ సహాయ సంఖ్య 1930 కు కాల్ చేయండి.",
        ],
        "actions_caution": [
            "సందేశంలో ఉన్న ఏ లింక్‌ను తెరవకండి.",
            "మీ అధికారిక బ్యాంకు యాప్ లేదా ప్రభుత్వ వెబ్‌సైట్‌ను మీరే నేరుగా తెరిచి చెక్ చేయండి.",
            "సందేహం ఉంటే కుటుంబ సభ్యుల సహాయం తీసుకోండి లేదా 1930 కు కాల్ చేయండి.",
        ],
        "actions_safe": [
            "అవసరమైతే మీ అధికారిక బ్యాంకు యాప్‌లో లావాదేవీని సరిచూసుకోండి.",
            "తెలియని సందేశాల్లోని నంబర్లకు కాల్ చేయకుండా, మీ బ్యాంకు కార్డు వెనుక ఉన్న నంబర్ లేదా 1930 కు మాత్రమే కాల్ చేయండి.",
        ],
    },
    "hi": {
        "verdict_high": "HIGH RISK - SCAM",
        "verdict_caution": "CAUTION",
        "verdict_safe": "LIKELY SAFE",
        "spoken_high": "सावधान! यह बहुत खतरनाक धोखाधड़ी का संदेश है।",
        "spoken_caution": "सावधान रहें! यह संदेश संदिग्ध लग रहा है।",
        "spoken_safe": "यह संदेश सुरक्षित लगता है। इसमें ठगी के सामान्य संकेत नहीं हैं।",
        "exp_high": "इस संदेश में आपके पैसे, गुप्त पिन या एक बार आने वाला कोड चुराने वाली धोखाधड़ी के गंभीर संकेत हैं।",
        "exp_caution": "इस संदेश में संदिग्ध दावा या अनजान लिंक है। कोई भी कदम उठाने से पहले सावधानी से जांच करें।",
        "exp_safe": "इसमें सामान्य ठगी के संकेत नहीं मिले। यह बैंक की सामान्य सूचना जैसा लगता है, फिर भी कभी अपना गुप्त कोड या पिन न बताएं।",
        "flags": {
            "upi_pin_receive": "इनाम या कैशबैक पाने के लिए पिन डालने या अनुरोध स्वीकार करने को कह रहा है। पिन डालने से आपके खाते से पैसे कट जाएंगे।",
            "otp_request": "आपसे एक बार आने वाला गुप्त कोड, बैंक पिन या कार्ड की गुप्त जानकारी मांग रहा है।",
            "urgency_threat": "आज रात खाता बंद होने या आज आखिरी तारीख होने का डर दिखाकर जल्दबाजी करा रहा है।",
            "suspicious_link": "असली सरकारी या बैंक वेबसाइट की जगह नकली या संदिग्ध वेब लिंक शामिल है।",
            "upfront_fee": "बड़ा इनाम या सरकारी बोनस पाने के लिए पहले छोटी फीस जमा करने को कह रहा है।",
            "prize_lure": "अचानक लॉटरी, बोनस या मुफ्त इनाम मिलने का लालच दे रहा है।",
            "safe_bank_alert": "पिन, गुप्त कोड या संदिग्ध लिंक मांगे बिना केवल सामान्य खाता सूचना और 1930 सहायता नंबर दिया गया है।",
        },
        "actions_high": [
            "किसी भी लिंक पर क्लिक न करें, अपना पिन न डालें और कोई भी गुप्त कोड किसी को न बताएं।",
            "संदेश भेजने वाले नंबर को तुरंत ब्लॉक करें और संदेश हटा दें।",
            "यदि आपने गलती से कोड या पिन बता दिया है या पैसे कट गए हैं, तो तुरंत राष्ट्रीय साइबर हेल्पलाइन 1930 पर कॉल करें।",
        ],
        "actions_caution": [
            "संदेश में दिए गए किसी भी लिंक को न खोलें।",
            "अपने असली बैंक ऐप या सरकारी वेबसाइट को सीधे खोलकर जांच करें।",
            "संदेह होने पर घर के किसी भरोसेमंद सदस्य से पूछें या 1930 पर कॉल करें।",
        ],
        "actions_safe": [
            "जरूरत होने पर अपने असली बैंक या भुगतान ऐप में लेनदेन की जांच करें।",
            "अनजान संदेश में लिखे फोन नंबर पर कॉल न करें; हमेशा बैंक कार्ड के पीछे दिए नंबर या 1930 का उपयोग करें।",
        ],
    },
}

RULE_PATTERNS = [
    (
        "upi_pin_receive",
        4,
        r"(enter|type|put|डालें|ఎంటర్).{0,40}(upi\s*pin|pin|పిన్|पिन).{0,55}(receive|cashback|win|prize|get|పొంద|వస్తాయి|पाने)"
        r"|(accept\s*request|రిక్వెస్ట్\s*accept|అంగీకరించ|request\s*accept|स्वीकार).{0,45}(pin|పిన్|पिन)",
    ),
    (
        "otp_request",
        4,
        r"(share|send|tell|give|చెప్ప|పంప|बताएं|दें).{0,40}(otp|pin|cvv|password|ओटीपी|ఓటీపీ|కోడ్|कोड)"
        r"|otp\s*(to|with)\s*(our\s*)?(officer|agent|अधिकारी|అధికారి)",
    ),
    (
        "urgency_threat",
        2,
        r"(blocked|suspended|last\s*date|urgent|tonight|immediately|expire|బ్లాక్|అత్యవసర|చివరి\s*తేదీ|బంద్|बंद\s*हो|जरूरी\s*सूचना|आखिरी\s*तारीख)",
    ),
    (
        "suspicious_link",
        3,
        r"(bit\.ly|tinyurl|\.xyz|\.top|\.tk|kyc-update|free-bonus|claim-now|http://)",
    ),
    (
        "upfront_fee",
        3,
        r"(processing\s*fee|registration\s*fee|pay\s*(rs\.?|₹)\s*\d+|ఫీజు\s*కట్ట|प्रोसेसिंग\s*फीस|फीस\s*भर)",
    ),
    (
        "prize_lure",
        2,
        r"(congratulations|won\s*(rs\.?|₹)|lottery|cashback|special\s*bonus|అభినందనలు|క్యాష్‌బ్యాక్|బహుమతి|बधाई\s*हो|कैशबैक|बोनस|इनाम)",
    ),
]


def _rule_based_analysis(message: str, language: str) -> Dict:
    lang = language if language in ("en", "te", "hi") else "en"
    copy = LOCALE_TEXT[lang]
    text_lower = message.lower()

    score = 0
    detected_keys: List[str] = []

    for key, weight, pattern in RULE_PATTERNS:
        if re.search(pattern, text_lower, re.IGNORECASE | re.UNICODE):
            score += weight
            detected_keys.append(key)

    has_url = bool(re.search(r"https?://|bit\.ly|tinyurl|\.xyz|\.top", text_lower))
    looks_like_bank_alert = bool(
        re.search(r"(xx\d{3,4}|upi\s*ref|debited|credited|డెబిట్|डेबिट)", text_lower)
        and "1930" in text_lower
        and not has_url
        and "upi_pin_receive" not in detected_keys
        and "otp_request" not in detected_keys
    )

    if looks_like_bank_alert and score == 0:
        risk_level = copy["verdict_safe"]
        spoken_verdict = copy["spoken_safe"]
        explanation = copy["exp_safe"]
        red_flags = [copy["flags"]["safe_bank_alert"]]
        action_steps = copy["actions_safe"]
    elif score >= 4:
        risk_level = copy["verdict_high"]
        spoken_verdict = copy["spoken_high"]
        explanation = copy["exp_high"]
        red_flags = [copy["flags"][k] for k in detected_keys]
        action_steps = copy["actions_high"]
    elif score >= 2 or has_url:
        risk_level = copy["verdict_caution"]
        spoken_verdict = copy["spoken_caution"]
        explanation = copy["exp_caution"]
        red_flags = [copy["flags"][k] for k in detected_keys] or [copy["flags"]["suspicious_link"]]
        action_steps = copy["actions_caution"]
    else:
        risk_level = copy["verdict_safe"]
        spoken_verdict = copy["spoken_safe"]
        explanation = copy["exp_safe"]
        red_flags = [copy["flags"]["safe_bank_alert"]]
        action_steps = copy["actions_safe"]

    spoken_summary = f"{spoken_verdict} {explanation} {' '.join(red_flags)} {' '.join(action_steps)}"

    return {
        "risk_level": risk_level,
        "spoken_verdict": spoken_verdict,
        "spoken_summary": spoken_summary,
        "explanation": explanation,
        "red_flags": red_flags,
        "action_steps": action_steps,
        "helpline": "1930",
        "language": lang,
        "source": "smart_fallback",
    }


def _gemini_scam_analysis(message: str, language: str) -> Dict:
    from google import genai

    lang_map = {"en": "English", "te": "Telugu", "hi": "Hindi"}
    lang_name = lang_map.get(language, "English")
    copy = LOCALE_TEXT.get(language, LOCALE_TEXT["en"])
    prompt = (
        f"You are a cyber fraud protection expert for rural smartphone users in India. "
        f"Analyze this message for scam/phishing/UPI fraud indicators.\n"
        f"Respond in natural, simple spoken {lang_name} (avoid raw English jargon in Telugu/Hindi) as STRICT JSON with keys:\n"
        f"- risk_level: MUST be exactly one of \"HIGH RISK - SCAM\", \"CAUTION\", or \"LIKELY SAFE\"\n"
        f"- explanation: 1-2 plain sentences in {lang_name}\n"
        f"- red_flags: array of 1-4 bullet strings in {lang_name}\n"
        f"- action_steps: array of 2-3 immediate action strings in {lang_name} (include 1930 helpline when risky)\n"
        f"Message to analyze:\n{message}"
    )

    client = genai.Client(api_key=Config.GEMINI_API_KEY)
    response = client.models.generate_content(model=Config.GEMINI_MODEL, contents=prompt)
    raw = (response.text or "").strip()
    if raw.startswith("```"):
        raw = raw.strip("`").replace("json", "", 1).strip()

    parsed = json.loads(raw)
    risk = parsed.get("risk_level", "CAUTION")
    if risk not in ("HIGH RISK - SCAM", "CAUTION", "LIKELY SAFE"):
        risk = "CAUTION"

    spoken_verdict = (
        copy["spoken_high"]
        if risk == "HIGH RISK - SCAM"
        else copy["spoken_caution"]
        if risk == "CAUTION"
        else copy["spoken_safe"]
    )
    explanation = str(parsed.get("explanation", "")).strip()
    red_flags = [str(item) for item in parsed.get("red_flags", []) if item]
    action_steps = [str(item) for item in parsed.get("action_steps", []) if item]

    return {
        "risk_level": risk,
        "spoken_verdict": spoken_verdict,
        "spoken_summary": f"{spoken_verdict} {explanation} {' '.join(red_flags)} {' '.join(action_steps)}",
        "explanation": explanation,
        "red_flags": red_flags,
        "action_steps": action_steps,
        "helpline": "1930",
        "language": language,
        "source": "gemini",
    }


def analyze_scam_message(message: str, language: str) -> Dict:
    """Analyze a suspicious SMS, WhatsApp forward, call script, or payment prompt."""
    lang = language if language in ("en", "te", "hi") else "en"
    clean_msg = (message or "").strip()
    if not clean_msg:
        return _rule_based_analysis("", lang)

    if Config.GEMINI_API_KEY:
        try:
            result = _gemini_scam_analysis(clean_msg, lang)
            if result["explanation"] and result["action_steps"]:
                return result
        except Exception as exc:  # noqa: BLE001
            logger.warning("Gemini scam analysis failed; using rule-based analyzer: %s", exc)

    return _rule_based_analysis(clean_msg, lang)
