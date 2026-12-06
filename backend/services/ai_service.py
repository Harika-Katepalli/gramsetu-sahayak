"""Multilingual AI Assistant service with Gemini integration and smart fallback."""

import json
import logging
from typing import Dict, List

from config import Config

logger = logging.getLogger(__name__)

LANGUAGE_NAMES = {
    "en": "English",
    "te": "Telugu (తెలుగు)",
    "hi": "Hindi (हिंदी)",
}

# Rich prebuilt multilingual knowledge base written in natural spoken English, Telugu, and Hindi.
FALLBACK_TOPICS: List[Dict] = [
    {
        "id": "upi_safety",
        "keywords": [
            "upi", "fake", "link", "qr", "pin", "cashback", "collect", "pay", "gpay",
            "phonepe", "bhim", "paytm", "money", "receive", "send",
            "యూపీఐ", "లింక్", "నకిలీ", "పిన్", "క్యాష్", "డబ్బు", "చెల్లింపు",
            "यूपीआई", "लिंक", "नकली", "पिन", "कैशबैक", "पैसे", "भुगतान",
        ],
        "responses": {
            "en": {
                "answer": (
                    "To spot a fake UPI link or request:\n"
                    "1. Remember the Golden Rule: You ONLY enter your UPI PIN to SEND money, NEVER to receive money or cashback.\n"
                    "2. Check if the screen asks you to pay or accept a money request. Reject unexpected requests immediately.\n"
                    "3. Verify the exact receiver name shown in your app before typing your PIN.\n"
                    "4. Never click payment links sent by strangers on WhatsApp or SMS."
                ),
                "safety_tip": "Never share your UPI PIN, OTP, or install screen-sharing apps like AnyDesk.",
            },
            "te": {
                "answer": (
                    "నకిలీ డిజిటల్ చెల్లింపు లింక్ లేదా మోసపూరిత అభ్యర్థనను ఇలా గుర్తించండి:\n"
                    "1. ముఖ్య నియమం: డబ్బు పంపడానికి మాత్రమే రహస్య పిన్ నమోదు చేయాలి. డబ్బు లేదా క్యాష్‌బ్యాక్ పొందడానికి పిన్ ఎప్పుడూ అవసరం లేదు.\n"
                    "2. స్క్రీన్‌పై డబ్బు చెల్లించమని అభ్యర్థన వస్తే వెంటనే తిరస్కరించండి.\n"
                    "3. పిన్ నమోదు చేసే ముందు యాప్‌లో కనిపించే అవతలి వ్యక్తి అసలు పేరును తప్పకుండా సరిచూసుకోండి.\n"
                    "4. వాట్సాప్ లేదా సందేశాల ద్వారా తెలియని వ్యక్తులు పంపే డబ్బు లింక్‌లను ఎప్పుడూ తెరవకండి."
                ),
                "safety_tip": "మీ రహస్య పిన్ లేదా ఒకసారి వచ్చే కోడ్ ఎవరికీ చెప్పకండి; ఫోన్ స్క్రీన్ చూపే యాప్‌లు వేసుకోకండి.",
            },
            "hi": {
                "answer": (
                    "नकली डिजिटल भुगतान लिंक या धोखे वाले अनुरोध को ऐसे पहचानें:\n"
                    "1. सुनहरा नियम: गुप्त पिन केवल पैसे भेजने के लिए डाला जाता है, पैसे या इनाम पाने के लिए कभी नहीं।\n"
                    "2. यदि स्क्रीन पर पैसे भेजने का अनुरोध दिखे, तो तुरंत मना कर दें।\n"
                    "3. पिन डालने से पहले ऐप में सामने वाले व्यक्ति या दुकान का सही नाम ज़रूर देखें।\n"
                    "4. व्हाट्सऐप या संदेश में अनजान लोगों द्वारा भेजे गए भुगतान लिंक पर कभी क्लिक न करें।"
                ),
                "safety_tip": "अपना गुप्त पिन या एक बार आने वाला कोड किसी को न बताएं और फोन स्क्रीन दिखाने वाले ऐप न डालें।",
            },
        },
    },
    {
        "id": "digilocker",
        "keywords": [
            "digilocker", "certificate", "document", "marksheet", "license", "download", "fetch",
            "డిజిలాకర్", "సర్టిఫికెట్", "పత్రం", "డౌన్‌లోడ్", "ధృవీకరణ",
            "डिजिलॉकर", "प्रमाणपत्र", "डाउनलोड", "दस्तावेज", "कागज",
        ],
        "responses": {
            "en": {
                "answer": (
                    "How to download a verified certificate from DigiLocker:\n"
                    "1. Install the official DigiLocker app published by the Government of India.\n"
                    "2. Log in with your mobile number or Aadhaar number and enter the verification code.\n"
                    "3. Open Search and choose your state board, revenue office, or transport department.\n"
                    "4. Enter your roll number or certificate number once to save your digitally verified document."
                ),
                "safety_tip": "Always sign out if you log in on a shared phone or internet center.",
            },
            "te": {
                "answer": (
                    "డిజిలాకర్ నుండి ప్రభుత్వ ధృవీకరణ పత్రాన్ని ఇలా పొందండి:\n"
                    "1. భారత ప్రభుత్వం విడుదల చేసిన అసలైన డిజిలాకర్ యాప్‌ను మాత్రమే తెరవండి.\n"
                    "2. మీ మొబైల్ నంబర్ లేదా ఆధార్ నంబర్ ఇచ్చి ఫోన్‌కు వచ్చే సంఖ్యతో లాగిన్ అవ్వండి.\n"
                    "3. వెతుకు విభాగంలో మీ రాష్ట్ర బోర్డు, రెవెన్యూ లేదా రవాణా శాఖను ఎంచుకోండి.\n"
                    "4. మీ రోల్ నంబర్ లేదా పత్రం సంఖ్య ఇస్తే డిజిటల్ ముద్ర ఉన్న అసలు పత్రం మీ ఖాతాలో భద్రపడుతుంది."
                ),
                "safety_tip": "ఇతరుల ఫోన్ లేదా ఇంటర్నెట్ సెంటర్‌లో లాగిన్ అయితే పని అయ్యాక తప్పకుండా బయటకు రావడం మర్చిపోకండి.",
            },
            "hi": {
                "answer": (
                    "डिजिलॉकर से सरकारी प्रमाणपत्र ऐसे प्राप्त करें:\n"
                    "1. भारत सरकार द्वारा जारी असली डिजिलॉकर ऐप ही अपने फोन में खोलें।\n"
                    "2. अपने मोबाइल नंबर या आधार नंबर और फोन पर आए कोड से लॉगिन करें।\n"
                    "3. खोज वाले भाग में जाकर अपना राज्य बोर्ड, राजस्व या परिवहन विभाग चुनें।\n"
                    "4. अपना रोल नंबर या प्रमाणपत्र संख्या डालें, जिससे सरकारी मुहर वाला प्रमाणपत्र सुरक्षित हो जाएगा।"
                ),
                "safety_tip": "यदि आपने किसी दूसरे के फोन या जनसेवा केंद्र पर लॉगिन किया है, तो काम के बाद खाता बंद करना न भूलें।",
            },
        },
    },
    {
        "id": "phone_privacy",
        "keywords": [
            "share", "phone", "call", "otp", "cvv", "password", "kyc", "bank", "block", "scam", "fraud", "aadhaar",
            "ఫోన్", "కాల్", "చెప్పకూడదు", "ఓటీపీ", "ఆధార్", "బ్యాంకు", "మోసం", "రహస్య",
            "फोन", "कॉल", "बताना", "ओटीपी", "आधार", "बैंक", "धोखा", "ठगी", "गुप्त",
        ],
        "responses": {
            "en": {
                "answer": (
                    "NEVER share these 5 things on any phone call, SMS, or WhatsApp:\n"
                    "1. One-Time Passwords (OTP) from bank, Aadhaar, or payment apps.\n"
                    "2. Your 4 or 6-digit UPI PIN or ATM PIN.\n"
                    "3. Debit card number, expiry date, or 3-digit security code on the back.\n"
                    "4. Net-banking password or private identity details.\n"
                    "5. Never install remote screen-sharing apps when a caller asks."
                ),
                "safety_tip": "Real banks NEVER ask for OTP or PIN on a call. Report fraud calls immediately to 1930.",
            },
            "te": {
                "answer": (
                    "ఫోన్ కాల్ లేదా సందేశంలో ఈ ఐదు వివరాలు ఎవరికీ ఎప్పటికీ చెప్పకండి:\n"
                    "1. బ్యాంకు, ఆధార్ లేదా చెల్లింపు యాప్‌ల నుండి ఫోన్‌కు వచ్చే రహస్య సంఖ్యలు.\n"
                    "2. మీ నాలుగు లేదా ఆరు అంకెల చెల్లింపు పిన్ లేదా ఏటీఎం పిన్.\n"
                    "3. బ్యాంకు కార్డు సంఖ్య, గడువు తేదీ మరియు కార్డు వెనుక ఉండే మూడు అంకెల సంఖ్య.\n"
                    "4. బ్యాంకు ఖాతా పాస్‌వర్డ్ లేదా వ్యక్తిగత వేలిముద్ర వివరాలు.\n"
                    "5. ఫోన్ చేసిన వారు చెప్పినట్లు మీ స్క్రీన్‌ను ఇతరులకు చూపే యాప్‌లు ఎప్పుడూ వేసుకోకండి."
                ),
                "safety_tip": "అసలైన బ్యాంకులు ఫోన్‌లో ఎప్పుడూ పిన్ లేదా రహస్య సంఖ్యలు అడగవు. మోసం జరిగితే వెంటనే 1930 కు కాల్ చేయండి.",
            },
            "hi": {
                "answer": (
                    "फोन कॉल या संदेश में ये पांच बातें कभी किसी को न बताएं:\n"
                    "1. बैंक, आधार या भुगतान ऐप से आने वाला एक बार का गुप्त कोड।\n"
                    "2. आपका चार या छह अंकों का भुगतान पिन या एटीएम पिन।\n"
                    "3. बैंक कार्ड का नंबर, समाप्ति तिथि और कार्ड के पीछे लिखा तीन अंकों का गुप्त नंबर।\n"
                    "4. बैंक खाते का पासवर्ड या निजी पहचान की जानकारी।\n"
                    "5. अनजान कॉलर के कहने पर फोन स्क्रीन दिखाने वाला कोई ऐप कभी डाउनलोड न करें।"
                ),
                "safety_tip": "असली बैंक कभी फोन पर गुप्त कोड या पिन नहीं मांगता। ठगी होने पर तुरंत 1930 पर कॉल करें।",
            },
        },
    },
    {
        "id": "welfare_portals",
        "keywords": [
            "scheme", "welfare", "government", "gov.in", "pension", "kisan", "ration", "scholarship", "website", "portal",
            "పథకం", "ప్రభుత్వ", "వెబ్‌సైట్", "రేషన్", "పెన్షన్", "రైతు", "సంక్షేమ",
            "योजना", "सरकारी", "वेबसाइट", "राशन", "पेंशन", "किसान", "कल्याण",
        ],
        "responses": {
            "en": {
                "answer": (
                    "How to check if a government welfare website is real:\n"
                    "1. Look at the website ending: Official Indian government sites end in '.gov.in' or '.nic.in'.\n"
                    "2. Avoid links ending in '.com', '.xyz', or shortened links shared on WhatsApp.\n"
                    "3. Government schemes never ask you to pay a fee via UPI or enter your bank PIN to get free benefits.\n"
                    "4. When unsure, verify with your nearest Gram Panchayat office or Common Service Center."
                ),
                "safety_tip": "You can check any suspicious scheme message in our Safety Check tab right now.",
            },
            "te": {
                "answer": (
                    "ప్రభుత్వ సంక్షేమ వెబ్‌సైట్ అసలైనదో కాదో ఇలా తెలుసుకోండి:\n"
                    "1. అధికారిక భారత ప్రభుత్వ వెబ్‌సైట్లు ఎల్లప్పుడూ డాట్ జివోవి డాట్ ఇన్ లేదా డాట్ ఎన్‌ఐసి డాట్ ఇన్ తో ముగుస్తాయి.\n"
                    "2. వాట్సాప్‌లో వచ్చే చిన్న లింక్‌లు లేదా డాట్ కామ్, డాట్ ఎక్స్‌వైజెడ్ లింక్‌లను నమ్మకండి.\n"
                    "3. ఉచిత ప్రభుత్వ పథకం డబ్బు పొందడానికి ముందుగా ఫీజు కట్టాలని లేదా పిన్ ఇవ్వాలని ఎప్పుడూ అడగరు.\n"
                    "4. సందేహం ఉంటే మీ గ్రామ సచివాలయం లేదా మీసేవ కేంద్రంలో అడిగి నిర్ధారించుకోండి."
                ),
                "safety_tip": "అనుమానాస్పద సందేశాన్ని మన భద్రత తనిఖీ విభాగంలో వేసి వెంటనే పరీక్షించండి.",
            },
            "hi": {
                "answer": (
                    "सरकारी योजना की वेबसाइट असली है या नहीं, ऐसे जांचें:\n"
                    "1. असली भारतीय सरकारी वेबसाइट के अंत में हमेशा डॉट जीओवी डॉट इन या डॉट एनआईसी डॉट इन लिखा होता है।\n"
                    "2. व्हाट्सऐप पर आने वाले छोटे लिंक या डॉट कॉम, डॉट एक्सवाईजेड वाले लिंक पर भरोसा न करें।\n"
                    "3. सरकारी योजना का लाभ पाने के लिए कभी भी पहले फीस या बैंक पिन नहीं मांगा जाता।\n"
                    "4. संदेह होने पर अपने ग्राम पंचायत कार्यालय या जनसेवा केंद्र से पुष्टि करें।"
                ),
                "safety_tip": "आप किसी भी संदिग्ध योजना संदेश को हमारी सुरक्षा जांच में डालकर तुरंत परख सकते हैं।",
            },
        },
    },
]

DEFAULT_FALLBACK = {
    "en": {
        "answer": (
            "I can help you stay safe with digital payments, Aadhaar, DigiLocker, and government welfare schemes.\n"
            "Try asking about:\n"
            "• Checking if a UPI link or money request is fake\n"
            "• Downloading certificates from DigiLocker\n"
            "• Protecting your OTP, PIN, and Aadhaar on phone calls\n"
            "• Checking real government welfare websites"
        ),
        "safety_tip": "If you ever lose money to a digital scam in India, call Helpline 1930 immediately.",
    },
    "te": {
        "answer": (
            "డిజిటల్ చెల్లింపులు, ఆధార్, డిజిలాకర్ మరియు ప్రభుత్వ పథకాలను సురక్షితంగా ఉపయోగించడంలో నేను మీకు సహాయం చేస్తాను.\n"
            "మీరు వీటి గురించి అడగవచ్చు:\n"
            "• నకిలీ చెల్లింపు లింక్‌లు మరియు క్యాష్‌బ్యాక్ మోసాలను గుర్తించడం\n"
            "• డిజిలాకర్ నుండి ప్రభుత్వ పత్రాలు పొందడం\n"
            "• ఫోన్ కాల్‌లో పిన్, రహస్య సంఖ్యలు మరియు ఆధార్ వివరాలు కాపాడుకోవడం\n"
            "• అసలైన ప్రభుత్వ వెబ్‌సైట్లను గుర్తించడం"
        ),
        "safety_tip": "ఆన్‌లైన్ మోసం జరిగితే వెంటనే భారత ప్రభుత్వ సైబర్ సహాయ సంఖ్య 1930 కు కాల్ చేయండి.",
    },
    "hi": {
        "answer": (
            "मैं डिजिटल भुगतान, आधार, डिजिलॉकर और सरकारी योजनाओं को सुरक्षित रूप से उपयोग करने में आपकी मदद कर सकता हूं।\n"
            "आप इन विषयों पर पूछ सकते हैं:\n"
            "• नकली भुगतान लिंक या कैशबैक धोखाधड़ी की पहचान\n"
            "• डिजिलॉकर से प्रमाणपत्र प्राप्त करना\n"
            "• फोन कॉल पर गुप्त कोड, पिन और आधार की सुरक्षा\n"
            "• असली सरकारी पोर्टल की पहचान"
        ),
        "safety_tip": "यदि कभी डिजिटल ठगी हो जाए, तो तुरंत राष्ट्रीय साइबर हेल्पलाइन 1930 पर कॉल करें।",
    },
}


def get_ai_mode() -> str:
    """Return active AI execution mode."""
    return "gemini" if Config.GEMINI_API_KEY else "smart_fallback"


def _match_fallback_topic(question: str, language: str) -> Dict[str, str]:
    lang = language if language in ("en", "te", "hi") else "en"
    q_lower = question.lower()

    best_topic = None
    best_score = 0
    for topic in FALLBACK_TOPICS:
        score = sum(1 for kw in topic["keywords"] if kw in q_lower)
        if score > best_score:
            best_score = score
            best_topic = topic

    if best_topic and best_score > 0:
        return best_topic["responses"][lang]
    return DEFAULT_FALLBACK[lang]


def _ask_gemini(question: str, language: str) -> Dict[str, str]:
    from google import genai

    lang_label = LANGUAGE_NAMES.get(language, "English")
    prompt = (
        f"You are a warm, respectful digital literacy assistant helping first-time smartphone users "
        f"in rural India. Answer the user's question in simple, natural spoken {lang_label} using short numbered steps "
        f"and avoiding unnecessary English jargon when answering in Telugu or Hindi.\n"
        f"Return STRICT JSON with exactly two string keys: \"answer\" and \"safety_tip\".\n"
        f"User question: {question}"
    )

    client = genai.Client(api_key=Config.GEMINI_API_KEY)
    response = client.models.generate_content(
        model=Config.GEMINI_MODEL,
        contents=prompt,
    )
    raw_text = (response.text or "").strip()
    if raw_text.startswith("```"):
        raw_text = raw_text.strip("`").replace("json", "", 1).strip()

    parsed = json.loads(raw_text)
    answer = str(parsed.get("answer", "")).strip()
    safety_tip = str(parsed.get("safety_tip", "")).strip()
    if not answer:
        raise ValueError("Empty Gemini answer")
    return {"answer": answer, "safety_tip": safety_tip}


def ask_assistant(question: str, language: str) -> Dict[str, str]:
    """Answer a user's digital literacy question in the requested language."""
    lang = language if language in ("en", "te", "hi") else "en"
    clean_question = (question or "").strip()
    if not clean_question:
        fallback = DEFAULT_FALLBACK[lang]
        return {**fallback, "source": "smart_fallback", "language": lang}

    if Config.GEMINI_API_KEY:
        try:
            gemini_result = _ask_gemini(clean_question, lang)
            return {**gemini_result, "source": "gemini", "language": lang}
        except Exception as exc:  # noqa: BLE001
            logger.warning("Gemini API failed; falling back to Built-in Knowledge Mode: %s", exc)

    fallback = _match_fallback_topic(clean_question, lang)
    return {**fallback, "source": "smart_fallback", "language": lang}
