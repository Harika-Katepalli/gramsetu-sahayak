"""Multilingual seed data for walkthroughs, starter chips, examples, and scam samples."""

WALKTHROUGHS = [
    {
        "id": "upi-payments",
        "icon": "indian-rupee",
        "category": "payments",
        "sort_order": 1,
        "translations": {
            "en": {
                "title": "UPI Digital Payments",
                "summary": "Step-by-step PhonePe / Google Pay / Paytm style payment guide—sending money safely vs. receiving money.",
                "key_rule": "Golden Rule: You ONLY enter your UPI PIN to SEND money, NEVER to receive money or cashback.",
                "examples": [
                    {
                        "type": "safe",
                        "title": "Real Example 1: Paying ₹50 at Ramesh Kirana Store",
                        "scenario": "You buy groceries worth ₹50. You scan the shop QR or type ramesh-kirana@upi. Your app shows 'Paying Ramesh Kirana Store'. You type 50, enter your 4-digit PIN privately, and see a green 'Payment Successful' tick.",
                        "takeaway": "Always confirm the shopkeeper's registered name on screen before entering your PIN.",
                    },
                    {
                        "type": "scam",
                        "title": "Real Example 2: Fake 'Enter PIN for ₹500 Cashback' Trap",
                        "scenario": "A stranger calls or sends a popup saying 'You won ₹500 cashback! Tap Accept and enter your UPI PIN to receive money.' If you enter your PIN, ₹500 is DEDUCTED from your bank instead.",
                        "takeaway": "Receiving money NEVER needs a PIN. Tap Decline/Reject immediately.",
                    },
                ],
                "mistakes_to_avoid": [
                    "Entering your UPI PIN when someone says they are sending you a refund, prize, or OLX payment.",
                    "Installing screen-sharing apps like AnyDesk or QuickSupport when a caller offers 'help'.",
                    "Paying without checking whether the screen says 'Pay' or 'Request/Collect'.",
                ],
                "steps": [
                    {
                        "step_number": 1,
                        "title": "Open Only Your Trusted UPI App",
                        "instruction": "Use official apps like BHIM, PhonePe, Google Pay, or Paytm from Google Play Store. Never open random payment links sent on SMS or WhatsApp.",
                        "safety_tip": "Keep a phone screen lock or fingerprint lock enabled at all times.",
                    },
                    {
                        "step_number": 2,
                        "title": "Scan Shop QR or Type UPI ID Carefully",
                        "instruction": "Tap 'Scan Any QR' at the shop counter or enter the exact UPI ID (example: ramesh-kirana@upi).",
                        "safety_tip": "Check the registered account name (e.g., 'Ramesh Kirana Store') before typing the amount.",
                    },
                    {
                        "step_number": 3,
                        "title": "Check Amount & Action Label ('Pay' vs 'Request')",
                        "instruction": "Type the exact rupees (for example ₹50). Confirm the button says 'Pay ₹50' and not a sudden collect request from an unknown person.",
                        "safety_tip": "To receive money from someone, simply give your mobile number or QR—never type your PIN.",
                    },
                    {
                        "step_number": 4,
                        "title": "Enter Your 4 or 6-Digit UPI PIN Privately",
                        "instruction": "Shield your phone keypad with your hand so nobody standing behind you at the shop can see your PIN.",
                        "safety_tip": "Never tell your UPI PIN or OTP to anyone, even if they claim to be bank staff.",
                    },
                    {
                        "step_number": 5,
                        "title": "Wait for Green Checkmark & Bank SMS",
                        "instruction": "Wait until the green 'Payment Successful' screen and your bank's debit SMS arrive before leaving the shop.",
                        "safety_tip": "If money is deducted for a failed payment, wait 24–48 hours or use 'Help' inside the official app.",
                    },
                ],
            },
            "te": {
                "title": "యూపీఐ డిజిటల్ చెల్లింపులు",
                "summary": "ఫోన్‌పే, గూగుల్ పే వంటి యాప్‌లలో డబ్బు సురక్షితంగా పంపడం మరియు స్వీకరించడం ఎలాగో తెలుసుకోండి.",
                "key_rule": "ముఖ్య నియమం: డబ్బు పంపడానికి మాత్రమే రహస్య పిన్ నమోదు చేయాలి — డబ్బు లేదా క్యాష్‌బ్యాక్ పొందడానికి పిన్ ఎప్పుడూ అవసరం లేదు.",
                "examples": [
                    {
                        "type": "safe",
                        "title": "నిజమైన ఉదాహరణ 1: రమేష్ కిరాణా దుకాణంలో రూ. 50 చెల్లింపు",
                        "scenario": "మీరు రూ. 50 సరుకులు కొన్నారు. దుకాణం QR కోడ్ స్కాన్ చేసినప్పుడు లేదా ramesh-kirana@upi ఎంటర్ చేసినప్పుడు స్క్రీన్‌పై 'రమేష్ కిరాణా స్టోర్' అని కనిపిస్తుంది. 50 రూపాయలు రాసి మీ పిన్ వేయగానే ఆకుపచ్చ టిక్ వస్తుంది.",
                        "takeaway": "పిన్ వేసే ముందు స్క్రీన్‌పై దుకాణదారు అసలు పేరు సరిగ్గా ఉందో లేదో తప్పకుండా చూడండి.",
                    },
                    {
                        "type": "scam",
                        "title": "నిజమైన ఉదాహరణ 2: 'క్యాష్‌బ్యాక్ కోసం పిన్ వేయండి' అనే మోసం",
                        "scenario": "తెలియని వ్యక్తి ఫోన్ చేసి 'మీకు రూ. 500 బహుమతి వచ్చింది, డబ్బు రావడానికి మీ పిన్ వేయండి' అని అడుగుతాడు. మీరు పిన్ వేస్తే మీ బ్యాంక్ ఖాతా నుండి రూ. 500 కట్ అవుతాయి.",
                        "takeaway": "డబ్బు మనకు రావాలంటే ఎప్పుడూ పిన్ వేయాల్సిన అవసరం లేదు. వెంటనే ఆ అభ్యర్థనను తిరస్కరించండి.",
                    },
                ],
                "mistakes_to_avoid": [
                    "ఎవరైనా బహుమతి లేదా వాపసు డబ్బు పంపుతున్నామని చెప్పినప్పుడు పిన్ నమోదు చేయడం.",
                    "ఫోన్ చేసిన వారు చెప్పినట్లు మీ ఫోన్ స్క్రీన్ చూపే యాప్‌లు వేసుకోవడం.",
                    "దుకాణం పేరు సరిగ్గా చూడకుండా తొందరపడి డబ్బు పంపడం.",
                ],
                "steps": [
                    {
                        "step_number": 1,
                        "title": "నమ్మకమైన అధికారిక చెల్లింపు యాప్ మాత్రమే తెరవండి",
                        "instruction": "భీమ్, ఫోన్‌పే, గూగుల్ పే లేదా మీ బ్యాంకు అధికారిక యాప్ మాత్రమే వాడండి. వాట్సాప్‌లో వచ్చే తెలియని లింక్‌లను తెరవకండి.",
                        "safety_tip": "మీ ఫోన్‌కు తప్పకుండా స్క్రీన్ లాక్ లేదా వేలిముద్ర లాక్ ఉంచుకోండి.",
                    },
                    {
                        "step_number": 2,
                        "title": "దుకాణం కోడ్ స్కాన్ చేసి పేరు నిర్ధారించండి",
                        "instruction": "దుకాణం వద్ద ఉన్న చదరపు కోడ్‌ను స్కాన్ చేయండి లేదా సరైన చెల్లింపు ఐడీని నమోదు చేయండి.",
                        "safety_tip": "రూపాయలు రాసే ముందు స్క్రీన్‌పై కనిపించే వ్యక్తి లేదా దుకాణం పేరు సరిగ్గా ఉందో చూడండి.",
                    },
                    {
                        "step_number": 3,
                        "title": "సరిగ్గా మొత్తం రాసి సందేశాన్ని చదవండి",
                        "instruction": "మీరు చెల్లించాల్సిన 50 రూపాయలు రాయండి. అది మీరు డబ్బు పంపుతున్నారో లేక ఎవరో డబ్బు అడుగుతున్నారో గమనించండి.",
                        "safety_tip": "ఇతరుల నుండి డబ్బు పొందాలంటే పిన్ అవసరం లేదు — మీ ఫోన్ నంబర్ లేదా కోడ్ ఇస్తే చాలు.",
                    },
                    {
                        "step_number": 4,
                        "title": "పక్కవారికి కనిపించకుండా రహస్య పిన్ నమోదు చేయండి",
                        "instruction": "దుకాణంలో పక్కన ఉన్నవారికి కనిపించకుండా చేత్తో కప్పి మీ నాలుగు లేదా ఆరు అంకెల రహస్య పిన్ వేయండి.",
                        "safety_tip": "మీ పిన్ లేదా ఫోన్‌కు వచ్చే రహస్య సంఖ్యను బ్యాంకు వాళ్ళమని చెప్పే వారికి కూడా చెప్పకండి.",
                    },
                    {
                        "step_number": 5,
                        "title": "ఆకుపచ్చ టిక్ మరియు బ్యాంక్ సందేశం నిర్ధారించండి",
                        "instruction": "స్క్రీన్‌పై చెల్లింపు పూర్తయిందని ఆకుపచ్చ గుర్తు మరియు బ్యాంకు సందేశం వచ్చే వరకు ఆగండి.",
                        "safety_tip": "చెల్లింపు విఫలమై డబ్బు కట్ అయితే కంగారు పడకండి; 24 గంటల్లో తిరిగి వస్తాయి లేదా యాప్ సహాయ విభాగంలో ఫిర్యాదు చేయండి.",
                    },
                ],
            },
            "hi": {
                "title": "यूपीआई (UPI) डिजिटल भुगतान",
                "summary": "फोनपे, गूगल पे या पेटीएम जैसे ऐप से सुरक्षित पैसे भेजना और पैसे पाने का सही तरीका समझें।",
                "key_rule": "सुनहरा नियम: गुप्त पिन केवल पैसे भेजने के लिए डालते हैं, पैसे या कैशबैक पाने के लिए कभी पिन नहीं डाला जाता।",
                "examples": [
                    {
                        "type": "safe",
                        "title": "असली उदाहरण 1: रमेश किराना दुकान पर ₹50 का भुगतान",
                        "scenario": "आपने ₹50 का सामान खरीदा। दुकान का कोड स्कैन करने या ramesh-kirana@upi लिखने पर स्क्रीन पर 'रमेश किराना स्टोर' नाम दिखता है। ₹50 लिखकर छिपाकर पिन डालते ही हरा निशान दिखता है।",
                        "takeaway": "पिन डालने से पहले स्क्रीन पर दुकानदार का असली नाम हमेशा ध्यान से पढ़ें।",
                    },
                    {
                        "type": "scam",
                        "title": "असली उदाहरण 2: '₹500 कैशबैक पाने के लिए पिन डालें' का जाल",
                        "scenario": "कोई अनजान व्यक्ति फोन या स्क्रीन पर कहता है 'आपको ₹500 इनाम मिला है, पैसे पाने के लिए पिन डालें।' पिन डालते ही आपके खाते से ₹500 कट जाएंगे।",
                        "takeaway": "पैसे मिलने के लिए कभी भी पिन नहीं डालना होता। ऐसे अनुरोध को तुरंत मना कर दें।",
                    },
                ],
                "mistakes_to_avoid": [
                    "किसी इनाम, कैशबैक या रिफंड के नाम पर अपना गुप्त पिन डालना।",
                    "मदद के नाम पर कॉलर के कहने पर फोन स्क्रीन दिखाने वाला ऐप डाउनलोड करना।",
                    "बिना नाम जांचे या 'पैसे भेजें' और 'पैसे मांगें' पढ़े बिना बटन दबाना।",
                ],
                "steps": [
                    {
                        "step_number": 1,
                        "title": "केवल भरोसेमंद आधिकारिक ऐप खोलें",
                        "instruction": "हमेशा भीम, फोनपे, गूगल पे, पेटीएम या अपने बैंक का असली ऐप इस्तेमाल करें। व्हाट्सऐप पर आए अनजान लिंक न खोलें।",
                        "safety_tip": "अपने फोन में हमेशा स्क्रीन लॉक या फिंगरप्रिंट लॉक लगाकर रखें।",
                    },
                    {
                        "step_number": 2,
                        "title": "दुकान का कोड स्कैन करें और नाम जांचें",
                        "instruction": "दुकानदार का चौकोर कोड स्कैन करें या सही भुगतान आईडी ध्यान से लिखें।",
                        "safety_tip": "रकम लिखने से पहले स्क्रीन पर दिखने वाला असली नाम ज़रूर मिलाएं।",
                    },
                    {
                        "step_number": 3,
                        "title": "सही रकम और स्क्रीन की लिखावट पढ़ें",
                        "instruction": "जितने रुपये देने हैं उतना लिखें और जांचें कि आप पैसे भेज रहे हैं, न कि किसी अनजान अनुरोध को स्वीकार कर रहे हैं।",
                        "safety_tip": "यदि कोई आपको पैसे भेज रहा है, तो आपको सिर्फ अपना नंबर या कोड दिखाना है — पिन कभी नहीं।",
                    },
                    {
                        "step_number": 4,
                        "title": "छिपाकर अपना गुप्त पिन डालें",
                        "instruction": "आसपास खड़े लोगों को दिखाए बिना अपना चार या छह अंकों का गुप्त पिन डालें।",
                        "safety_tip": "अपना पिन या एक बार आने वाला कोड बैंक अधिकारी बताने वाले कॉलर को भी न दें।",
                    },
                    {
                        "step_number": 5,
                        "title": "हरे निशान और बैंक संदेश की पुष्टि करें",
                        "instruction": "स्क्रीन पर भुगतान सफल होने का हरा निशान और बैंक का संदेश आने के बाद ही दुकान से चलें।",
                        "safety_tip": "यदि भुगतान असफल होने पर पैसे कट जाएं, तो घबराएं नहीं और ऐप के सहायता विकल्प में रिपोर्ट करें।",
                    },
                ],
            },
        },
    },
    {
        "id": "aadhaar-services",
        "icon": "fingerprint",
        "category": "identity",
        "sort_order": 2,
        "translations": {
            "en": {
                "title": "Other Linked Services (Aadhaar & Bank)",
                "summary": "Clear steps to check Aadhaar, bank subsidy seeding, mobile linking, and protect personal IDs.",
                "key_rule": "Use Masked Aadhaar (first 8 digits hidden) for routine copies, and NEVER share OTPs on phone calls.",
                "examples": [
                    {
                        "type": "safe",
                        "title": "Real Example 1: Checking Where Subsidy Money Goes",
                        "scenario": "Ramu wants to know which bank account receives his PM-KISAN or LPG subsidy. He visits myaadhaar.uidai.gov.in, checks 'Bank Seeding Status', and confirms his active SBI account is linked.",
                        "takeaway": "Always check bank seeding directly on the official .gov.in portal or at your bank branch.",
                    },
                    {
                        "type": "scam",
                        "title": "Real Example 2: Fake 'Update Aadhaar on Call' Trap",
                        "scenario": "A caller says 'Your Aadhaar or ration card will stop today. Tell me the OTP you just received.' Sharing that OTP lets scammers access your bank or SIM.",
                        "takeaway": "Aadhaar and ration updates ONLY happen at authorized Seva Kendras or official .gov.in websites.",
                    },
                ],
                "mistakes_to_avoid": [
                    "Posting photos of your full Aadhaar card, PAN, or ration card in WhatsApp groups.",
                    "Giving Aadhaar OTPs to unknown callers who promise faster pension or gas subsidy.",
                    "Sharing full 12-digit Aadhaar when a hotel or shop only needs identity proof (use Masked Aadhaar).",
                ],
                "steps": [
                    {
                        "step_number": 1,
                        "title": "Open Only Official '.gov.in' Portals",
                        "instruction": "Type myaadhaar.uidai.gov.in carefully in your browser. Look for '.gov.in' at the end before entering any number.",
                        "safety_tip": "Avoid clicking top Google ad links or forwarded WhatsApp links claiming 'free Aadhaar update'.",
                    },
                    {
                        "step_number": 2,
                        "title": "Keep Your Current Mobile Number Linked",
                        "instruction": "If you changed your SIM card, visit the nearest Aadhaar Seva Kendra or post office to link your new number (takes 5 minutes, small official fee).",
                        "safety_tip": "No private agent on phone or WhatsApp can link your mobile number to Aadhaar.",
                    },
                    {
                        "step_number": 3,
                        "title": "Download Masked Aadhaar for Everyday Sharing",
                        "instruction": "On myAadhaar, tick 'Do you want a masked Aadhaar?' so the first 8 digits show as XXXX-XXXX on the PDF.",
                        "safety_tip": "Masked Aadhaar is legally valid for travel, SIM, and basic verification while hiding your full number.",
                    },
                    {
                        "step_number": 4,
                        "title": "Verify Bank Account & Ration Seeding Status",
                        "instruction": "Log into myAadhaar and tap 'Bank Seeding Status' to make sure your active bank account is connected for Direct Benefit Transfer (DBT).",
                        "safety_tip": "If a bank account is closed, update seeding at your active bank branch immediately.",
                    },
                    {
                        "step_number": 5,
                        "title": "Turn On Biometric Lock When Not Needed",
                        "instruction": "Use the 'Lock/Unlock Biometrics' button on myAadhaar so nobody can misuse your thumbprint at unauthorized places.",
                        "safety_tip": "You can unlock it for 10 minutes whenever you need thumbprint verification at a ration shop or bank.",
                    },
                ],
            },
            "te": {
                "title": "ఇతర అనుసంధాన సేవలు (ఆధార్ & బ్యాంక్)",
                "summary": "ఆధార్, బ్యాంకు ఖాతా అనుసంధానం మరియు మొబైల్ నంబర్ సురక్షితంగా ఎలా చూసుకోవాలో సులభంగా తెలుసుకోండి.",
                "key_rule": "సాధారణ అవసరాలకు మొదటి ఎనిమిది అంకెలు దాచి ఉండే ఆధార్ కాపీ వాడండి — ఫోన్‌లో ఎప్పుడూ రహస్య కోడ్ చెప్పకండి.",
                "examples": [
                    {
                        "type": "safe",
                        "title": "నిజమైన ఉదాహరణ 1: ప్రభుత్వ డబ్బు ఏ బ్యాంకులో పడుతుందో చూడటం",
                        "scenario": "రాము తన రైతు సహాయం లేదా గ్యాస్ సబ్సిడీ ఏ బ్యాంకులో వస్తుందో చూడాలనుకున్నాడు. అతను అధికారిక ఆధార్ వెబ్‌సైట్‌లో బ్యాంక్ సీడింగ్ స్థితి తనిఖీ చేసి తన ఎస్‌బీఐ ఖాతా జత అయిందని నిర్ధారించుకున్నాడు.",
                        "takeaway": "బ్యాంకు అనుసంధాన వివరాలు ఎప్పుడూ అధికారిక ప్రభుత్వ వెబ్‌సైట్ లేదా బ్యాంకు శాఖలోనే చూసుకోండి.",
                    },
                    {
                        "type": "scam",
                        "title": "నిజమైన ఉదాహరణ 2: 'ఫోన్‌లోనే ఆధార్ అప్‌డేట్' అనే మోసం",
                        "scenario": "ఒక వ్యక్తి ఫోన్ చేసి 'ఈ రోజే మీ ఆధార్ లేదా రేషన్ కార్డు ఆగిపోతుంది, వెంటనే ఫోన్‌కు వచ్చిన కోడ్ చెప్పండి' అంటాడు. ఆ కోడ్ చెబితే మీ బ్యాంకు ఖాతా లేదా సిమ్ కార్డు ప్రమాదంలో పడుతుంది.",
                        "takeaway": "ఆధార్ మరియు రేషన్ మార్పులు కేవలం గ్రామ సచివాలయం లేదా ఆధార్ సేవా కేంద్రంలోనే జరుగుతాయి.",
                    },
                ],
                "mistakes_to_avoid": [
                    "మీ పూర్తి ఆధార్ లేదా రేషన్ కార్డు ఫోటోలను వాట్సాప్ గ్రూపులలో పెట్టడం.",
                    "పింఛను లేదా సబ్సిడీ త్వరగా వస్తుందని చెప్పే తెలియని కాలర్లకు రహస్య కోడ్ చెప్పడం.",
                    "చిన్న అవసరాలకు కూడా మొత్తం 12 అంకెల ఆధార్ కాపీ ఇవ్వడం (దాచిన అంకెల కాపీ వాడటం మేలు).",
                ],
                "steps": [
                    {
                        "step_number": 1,
                        "title": "అధికారిక ప్రభుత్వ వెబ్‌సైట్ మాత్రమే తెరవండి",
                        "instruction": "బ్రౌజర్‌లో చివర డాట్ జివోవి డాట్ ఇన్ ఉండే అధికారిక ఆధార్ వెబ్‌సైట్‌నే తెరవండి.",
                        "safety_tip": "వాట్సాప్‌లో వచ్చే 'ఉచిత ఆధార్ అప్‌డేట్' లింక్‌లను ఎప్పుడూ నొక్కకండి.",
                    },
                    {
                        "step_number": 2,
                        "title": "మీ ప్రస్తుత మొబైల్ నంబర్‌ను జత చేయించుకోండి",
                        "instruction": "మీరు కొత్త సిమ్ కార్డు తీసుకుంటే దగ్గరలోని ఆధార్ సేవా కేంద్రం లేదా పోస్టాఫీసులో మీ కొత్త నంబర్‌ను జత చేయండి.",
                        "safety_tip": "ఫోన్ కాల్ ద్వారా ఎవరూ మీ ఆధార్‌కు మొబైల్ నంబర్ జత చేయలేరు.",
                    },
                    {
                        "step_number": 3,
                        "title": "మొదటి అంకెలు దాచిన ఆధార్ కాపీ డౌన్‌లోడ్ చేయండి",
                        "instruction": "ఆధార్ కాపీ డౌన్‌లోడ్ చేసేటప్పుడు మొదటి ఎనిమిది అంకెలు దాచే ఐచ్ఛికం ఎంచుకోండి. ఇది అన్ని చోట్లా చెల్లుబాటు అవుతుంది.",
                        "safety_tip": "మీ పూర్తి ఆధార్ సంఖ్యను అనవసరంగా బయట వ్యక్తులకు చూపకండి.",
                    },
                    {
                        "step_number": 4,
                        "title": "బ్యాంక్ ఖాతా అనుసంధాన స్థితి చెక్ చేయండి",
                        "instruction": "ప్రభుత్వ సంక్షేమ డబ్బు నేరుగా ఏ బ్యాంకు ఖాతాలోకి వస్తుందో అధికారిక పోర్టల్‌లో తనిఖీ చేయండి.",
                        "safety_tip": "పాత బ్యాంక్ ఖాతా మూసివేసి ఉంటే వెంటనే మీ కొత్త బ్యాంక్ శాఖలో ఆధార్ జత చేయించండి.",
                    },
                    {
                        "step_number": 5,
                        "title": "అవసరం లేనప్పుడు వేలిముద్ర లాక్ వేసి ఉంచండి",
                        "instruction": "అధికారిక ఆధార్ పోర్టల్‌లో మీ వేలిముద్రలను లాక్ చేసి ఉంచితే ఎవరూ తప్పుగా వాడలేరు.",
                        "safety_tip": "రేషన్ దుకాణంలో లేదా బ్యాంకులో వేలిముద్ర అవసరమైనప్పుడు క్షణాల్లో మళ్ళీ తెరుచుకోవచ్చు.",
                    },
                ],
            },
            "hi": {
                "title": "अन्य जुड़ी सेवाएं (आधार व बैंक)",
                "summary": "आधार, बैंक खाते में सरकारी पैसा आना और मोबाइल नंबर सुरक्षित रखने के आसान व साफ कदम।",
                "key_rule": "आम कामों के लिए शुरुआती आठ अंक छिपी हुई आधार कॉपी इस्तेमाल करें और फोन पर कभी गुप्त कोड न बताएं।",
                "examples": [
                    {
                        "type": "safe",
                        "title": "असली उदाहरण 1: सरकारी पैसा किस बैंक खाते में आ रहा है जांचना",
                        "scenario": "रामू जानना चाहता था कि किसान सहायता या गैस सब्सिडी किस खाते में जाती है। उसने सरकारी आधार वेबसाइट पर बैंक सीडिंग की स्थिति जांची और पक्का किया कि उसका चालू एसबीआई खाता जुड़ा है।",
                        "takeaway": "बैंक जुड़ाव की जांच हमेशा सरकारी वेबसाइट या अपनी बैंक शाखा से ही करें।",
                    },
                    {
                        "type": "scam",
                        "title": "असली उदाहरण 2: 'फोन पर आधार अपडेट करें' वाला धोखा",
                        "scenario": "कोई अनजान व्यक्ति फोन करके कहता है 'आज आपका आधार या राशन कार्ड बंद हो जाएगा, फोन पर आया कोड बताएं।' कोड बताने से आपका बैंक खाता या सिम खतरे में पड़ सकता है।",
                        "takeaway": "आधार या राशन कार्ड में बदलाव केवल अधिकृत सेवा केंद्र या सरकारी वेबसाइट पर ही होते हैं।",
                    },
                ],
                "mistakes_to_avoid": [
                    "अपना पूरा आधार कार्ड, पैन या राशन कार्ड व्हाट्सऐप ग्रुप में भेजना।",
                    "पेंशन या सब्सिडी जल्दी दिलाने का वादा करने वाले अनजान कॉलर को गुप्त कोड बताना।",
                    "होटल या छोटी दुकान पर भी पूरे 12 अंक दिखाना (अंक छिपी आधार कॉपी उपयोग करें)।",
                ],
                "steps": [
                    {
                        "step_number": 1,
                        "title": "केवल असली सरकारी वेबसाइट खोलें",
                        "instruction": "ब्राउज़र में हमेशा अंत में डॉट जीओवी डॉट इन वाली आधिकारिक आधार वेबसाइट ही खोलें।",
                        "safety_tip": "व्हाट्सऐप पर आने वाले 'मुफ्त आधार अपडेट' जैसे लिंक पर कभी क्लिक न करें।",
                    },
                    {
                        "step_number": 2,
                        "title": "अपना चालू मोबाइल नंबर लिंक रखें",
                        "instruction": "यदि आपने सिम बदली है, तो नजदीकी आधार सेवा केंद्र या डाकघर जाकर नया नंबर लिंक करवाएं।",
                        "safety_tip": "कोई भी व्यक्ति फोन कॉल या व्हाट्सऐप के जरिए आपका नंबर आधार से नहीं जोड़ सकता।",
                    },
                    {
                        "step_number": 3,
                        "title": "अंक छिपा हुआ आधार डाउनलोड करें",
                        "instruction": "आधार कॉपी डाउनलोड करते समय शुरुआती आठ अंक छिपाने वाला विकल्प चुनें ताकि आपका पूरा नंबर सुरक्षित रहे।",
                        "safety_tip": "अंक छिपी आधार कॉपी यात्रा और सामान्य पहचान के लिए पूरी तरह मान्य है।",
                    },
                    {
                        "step_number": 4,
                        "title": "बैंक खाते से जुड़ाव (सीडिंग) जांचें",
                        "instruction": "आधिकारिक आधार वेबसाइट पर जांचें कि सरकारी लाभ का पैसा आपके किस चालू बैंक खाते में आ रहा है।",
                        "safety_tip": "यदि पुराना खाता बंद हो गया है, तो तुरंत नई बैंक शाखा में आधार लिंक कराएं।",
                    },
                    {
                        "step_number": 5,
                        "title": "जरूरत न होने पर अंगूठे का लॉक चालू रखें",
                        "instruction": "आधार पोर्टल में बायोमेट्रिक लॉक चालू कर दें ताकि कोई आपके अंगूठे के निशान का गलत उपयोग न कर सके।",
                        "safety_tip": "राशन दुकान या बैंक में अंगूठा लगाने से पहले आप इसे कुछ ही सेकंड में खोल सकते हैं।",
                    },
                ],
            },
        },
    },
    {
        "id": "digilocker-access",
        "icon": "folder-check",
        "category": "documents",
        "sort_order": 3,
        "translations": {
            "en": {
                "title": "DigiLocker Access",
                "summary": "Keep official digital certificates safely on your phone without carrying originals.",
                "key_rule": "Documents fetched directly from DigiLocker are legally valid across India.",
                "examples": [
                    {
                        "type": "safe",
                        "title": "Real Example: Showing Driving License or Marksheet",
                        "scenario": "Instead of carrying paper originals that can get lost or wet, open 'Issued Documents' inside DigiLocker to show your verified Driving License or 10th Certificate.",
                        "takeaway": "Certificates fetched directly inside DigiLocker carry an official digital verification seal.",
                    },
                ],
                "mistakes_to_avoid": [
                    "Downloading lookalike PDF locker apps instead of the official Government of India app.",
                    "Forgetting to log out after opening DigiLocker on a shop or friend's phone.",
                ],
                "steps": [
                    {
                        "step_number": 1,
                        "title": "Install Official DigiLocker App",
                        "instruction": "Download 'DigiLocker' published by 'National eGovernance Division, Government of India' from Google Play Store.",
                        "safety_tip": "Check the developer name before downloading any government app.",
                    },
                    {
                        "step_number": 2,
                        "title": "Sign In Using Aadhaar or Mobile",
                        "instruction": "Enter your mobile number or Aadhaar number and verify with the official OTP sent to your phone.",
                        "safety_tip": "Create a 6-digit security PIN you can remember easily, without sharing it.",
                    },
                    {
                        "step_number": 3,
                        "title": "Search for Your Certificate Issuer",
                        "instruction": "Tap 'Search', select your State Board, Transport Department, or Revenue Department.",
                        "safety_tip": "Use 'Issued Documents' rather than random camera photos—they carry a verified digital seal.",
                    },
                    {
                        "step_number": 4,
                        "title": "Fetch & Save Your Document",
                        "instruction": "Enter your roll number or certificate ID once to fetch your Caste, Income, Driving License, or Marksheet.",
                        "safety_tip": "Fetched documents stay in your 'Issued Documents' tab for anytime viewing.",
                    },
                    {
                        "step_number": 5,
                        "title": "Log Out on Shared Phones",
                        "instruction": "If you used someone else's phone or a common service center, always tap 'Sign Out' when finished.",
                        "safety_tip": "Never leave your DigiLocker logged in on a cyber cafe or shop computer.",
                    },
                ],
            },
            "te": {
                "title": "డిజిలాకర్ వినియోగం",
                "summary": "అసలు కాగితాలు పోతాయన్న భయం లేకుండా మీ ఫోన్‌లోనే ప్రభుత్వ పత్రాలను సురక్షితంగా ఉంచుకోండి.",
                "key_rule": "డిజిలాకర్ నుండి నేరుగా పొందిన పత్రాలు దేశవ్యాప్తంగా చట్టబద్ధంగా చెల్లుబాటు అవుతాయి.",
                "examples": [
                    {
                        "type": "safe",
                        "title": "నిజమైన ఉదాహరణ: డ్రైవింగ్ లైసెన్స్ లేదా మార్కుల పత్రం చూపించడం",
                        "scenario": "వర్షంలో లేదా ప్రయాణంలో అసలు కాగితాలు పోకుండా, డిజిలాకర్ లోని మీ జారీ చేసిన పత్రాల విభాగంలో ఉన్న డ్రైవింగ్ లైసెన్స్ లేదా పదో తరగతి పత్రాన్ని నేరుగా చూపించవచ్చు.",
                        "takeaway": "డిజిలాకర్‌లో సేవ్ చేసిన పత్రాలపై ప్రభుత్వ డిజిటల్ ముద్ర ఉంటుంది.",
                    },
                ],
                "mistakes_to_avoid": [
                    "ప్రభుత్వ యాప్ కాకుండా అదే పేరుతో ఉన్న నకిలీ యాప్‌లను డౌన్‌లోడ్ చేయడం.",
                    "ఇతరుల ఫోన్ లేదా నెట్ సెంటర్‌లో పని అయ్యాక లాగౌట్ చేయడం మర్చిపోవడం.",
                ],
                "steps": [
                    {
                        "step_number": 1,
                        "title": "అధికారిక డిజిలాకర్ యాప్ మాత్రమే వేసుకోండి",
                        "instruction": "ప్లే స్టోర్‌లో భారత ప్రభుత్వ నేషనల్ ఈ-గవర్నెన్స్ విభాగం విడుదల చేసిన డిజిలాకర్ యాప్‌నే డౌన్‌లోడ్ చేయండి.",
                        "safety_tip": "డౌన్‌లోడ్ చేసే ముందు తయారు చేసిన ప్రభుత్వ సంస్థ పేరును తప్పక చూడండి.",
                    },
                    {
                        "step_number": 2,
                        "title": "ఆధార్ లేదా మొబైల్ నంబర్‌తో లాగిన్ అవ్వండి",
                        "instruction": "మీ ఆధార్ లేదా ఫోన్ నంబర్ ఇచ్చి మీ ఫోన్‌కు వచ్చే రహస్య సంఖ్య ద్వారా లోపలికి వెళ్ళండి.",
                        "safety_tip": "మీరు గుర్తుంచుకునే ఆరు అంకెల రహస్య పిన్ పెట్టుకోండి, ఎవరికీ చెప్పకండి.",
                    },
                    {
                        "step_number": 3,
                        "title": "మీ పత్రం ఇచ్చే శాఖను ఎంచుకోండి",
                        "instruction": "వెతుకు విభాగంలోకి వెళ్లి మీ రాష్ట్ర విద్యా బోర్డు, రెవెన్యూ లేదా రవాణా శాఖను ఎంచుకోండి.",
                        "safety_tip": "ఫోటోల కంటే డిజిలాకర్ ఇచ్చే డిజిటల్ ముద్ర పత్రాలే అన్ని చోట్లా నమ్మకమైనవి.",
                    },
                    {
                        "step_number": 4,
                        "title": "పత్రాన్ని పొంది భద్రపరుచుకోండి",
                        "instruction": "మీ హాల్ టికెట్ లేదా పత్రం సంఖ్య ఇచ్చి ఆదాయ, కుల ధృవీకరణ లేదా డ్రైవింగ్ లైసెన్స్ పొందండి.",
                        "safety_tip": "ఒకసారి పొందిన పత్రాలు ఎప్పుడైనా చూసుకోవడానికి యాప్‌లో సిద్ధంగా ఉంటాయి.",
                    },
                    {
                        "step_number": 5,
                        "title": "ఇతరుల ఫోన్ వాడితే తప్పక బయటకు రండి",
                        "instruction": "మీరు ఇతరుల ఫోన్ లేదా ఇంటర్నెట్ సెంటర్ వాడితే పని అయ్యాక వెంటనే ఖాతా నుండి బయటకు రండి.",
                        "safety_tip": "మీ డిజిలాకర్ ఖాతాను ఎప్పటికీ ఇతరుల ఫోన్‌లో తెరిచి ఉంచకండి.",
                    },
                ],
            },
            "hi": {
                "title": "डिजिलॉकर उपयोग",
                "summary": "असली कागज गुम होने के डर के बिना अपने फोन में सरकारी प्रमाणपत्र सुरक्षित रखें।",
                "key_rule": "डिजिलॉकर से सीधे प्राप्त डिजिटल दस्तावेज़ पूरे भारत में कानूनी रूप से मान्य हैं।",
                "examples": [
                    {
                        "type": "safe",
                        "title": "असली उदाहरण: ड्राइविंग लाइसेंस या अंकतालिका दिखाना",
                        "scenario": "सफर में असली कागज ले जाने के बजाय आप डिजिलॉकर में सुरक्षित अपना ड्राइविंग लाइसेंस या दसवीं का प्रमाणपत्र सीधे अधिकारी को दिखा सकते हैं।",
                        "takeaway": "डिजिलॉकर में प्राप्त प्रमाणपत्रों पर सरकारी डिजिटल मुहर लगी होती है।",
                    },
                ],
                "mistakes_to_avoid": [
                    "सरकारी ऐप की जगह किसी नकली पीडीएफ ऐप को डाउनलोड कर लेना।",
                    "जनसेवा केंद्र या किसी और के फोन पर इस्तेमाल करने के बाद खाता बंद न करना।",
                ],
                "steps": [
                    {
                        "step_number": 1,
                        "title": "आधिकारिक डिजिलॉकर ऐप डाउनलोड करें",
                        "instruction": "प्ले स्टोर से भारत सरकार द्वारा जारी आधिकारिक डिजिलॉकर ऐप ही अपने फोन में डालें।",
                        "safety_tip": "ऐप डालने से पहले हमेशा सरकारी विभाग का नाम जांचें।",
                    },
                    {
                        "step_number": 2,
                        "title": "आधार या मोबाइल नंबर से लॉगिन करें",
                        "instruction": "अपना मोबाइल या आधार नंबर डालें और फोन पर आए गुप्त कोड से लॉगिन पूरा करें।",
                        "safety_tip": "अपना छह अंकों का सुरक्षा पिन किसी भी अनजान व्यक्ति को न बताएं।",
                    },
                    {
                        "step_number": 3,
                        "title": "संबंधित विभाग या बोर्ड चुनें",
                        "instruction": "खोज वाले भाग में जाकर अपना राज्य बोर्ड, राजस्व विभाग या परिवहन विभाग चुनें।",
                        "safety_tip": "फोटो की जगह डिजिलॉकर से प्राप्त डिजिटल प्रमाणपत्र पर सरकारी मुहर होती है।",
                    },
                    {
                        "step_number": 4,
                        "title": "अपना प्रमाणपत्र प्राप्त करके सेव करें",
                        "instruction": "अपना रोल नंबर या प्रमाणपत्र संख्या डालकर आय, जाति, मार्कशीट या लाइसेंस प्राप्त करें।",
                        "safety_tip": "एक बार सुरक्षित होने के बाद आप इन्हें कभी भी देख सकते हैं।",
                    },
                    {
                        "step_number": 5,
                        "title": "दूसरे के फोन पर काम पूरा होने पर बंद करें",
                        "instruction": "यदि आपने किसी और के फोन या जनसेवा केंद्र का उपयोग किया है, तो काम के तुरंत बाद खाता बंद करें।",
                        "safety_tip": "किसी साझा कंप्यूटर या फोन में अपना खाता खुला न छोड़ें।",
                    },
                ],
            },
        },
    },
    {
        "id": "welfare-portals",
        "icon": "landmark",
        "category": "welfare",
        "sort_order": 4,
        "translations": {
            "en": {
                "title": "Government Welfare Portals",
                "summary": "Spot genuine .gov.in welfare portals and avoid fake scheme registration scams.",
                "key_rule": "Official government schemes NEVER ask for a UPI fee or bank PIN to deposit free benefits.",
                "examples": [
                    {
                        "type": "scam",
                        "title": "Real Example: Fake 'PM Kisan ₹6000 Bonus' WhatsApp Link",
                        "scenario": "A message forwards 'bit.ly/pm-free-bonus' asking for a ₹99 UPI fee to get ₹6000. Genuine portals like pmkisan.gov.in NEVER charge UPI fees or use '.xyz' / 'bit.ly' links.",
                        "takeaway": "Always check that the website ends with '.gov.in' or '.nic.in'.",
                    },
                ],
                "mistakes_to_avoid": [
                    "Paying ₹50 or ₹99 'registration fees' via UPI to random WhatsApp numbers.",
                    "Typing ATM PIN, CVV, or bank passwords into scheme application forms.",
                ],
                "steps": [
                    {
                        "step_number": 1,
                        "title": "Check the Web Address Ending (.gov.in / .nic.in)",
                        "instruction": "Genuine portals look like pmkisan.gov.in or scholarships.gov.in. Beware of '.com', '.xyz', or '.top' links.",
                        "safety_tip": "Check the exact spelling before entering personal details.",
                    },
                    {
                        "step_number": 2,
                        "title": "Ignore Forwarded 'Free Cash / Laptop' Messages",
                        "instruction": "Scammers send viral WhatsApp forwards promising instant money or free phones to steal your data.",
                        "safety_tip": "Verify new schemes with your Gram Panchayat, CSC center, or official state portal.",
                    },
                    {
                        "step_number": 3,
                        "title": "Keep Required Details Ready Safely",
                        "instruction": "Before filling a form, keep your bank IFSC, account number, and masked ID details ready privately.",
                        "safety_tip": "Never enter your ATM PIN, CVV, or net-banking password on any welfare form.",
                    },
                    {
                        "step_number": 4,
                        "title": "Save Your Application Reference Number",
                        "instruction": "After submitting an official form, write down or screenshot the Application ID.",
                        "safety_tip": "Use that ID on the same official portal to track beneficiary status.",
                    },
                    {
                        "step_number": 5,
                        "title": "Report Fake Welfare Links Immediately",
                        "instruction": "If someone asks for a processing fee via UPI or threatens cancellation unless you pay, do not pay.",
                        "safety_tip": "Call 1930 or report at cybercrime.gov.in if you suspect fraud.",
                    },
                ],
            },
            "te": {
                "title": "ప్రభుత్వ సంక్షేమ పోర్టల్స్",
                "summary": "అసలైన ప్రభుత్వ వెబ్‌సైట్లను గుర్తించి నకిలీ పథకాల మోసాల నుండి తప్పించుకోండి.",
                "key_rule": "ప్రభుత్వ సంక్షేమ పథకాల డబ్బు పొందడానికి ముందుగా ఫీజు కట్టాలని లేదా బ్యాంక్ పిన్ ఇవ్వాలని ఎప్పుడూ అడగరు.",
                "examples": [
                    {
                        "type": "scam",
                        "title": "నిజమైన ఉదాహరణ: నకిలీ 'రైతు బోనస్ 6000' వాట్సాప్ లింక్",
                        "scenario": "వాట్సాప్‌లో ఒక చిన్న లింక్ పంపి 'రూ. 6000 పొందాలంటే ముందుగా రూ. 99 ఫీజు కట్టండి' అని అడుగుతారు. అసలైన ప్రభుత్వ వెబ్‌సైట్లు ఎప్పుడూ ఫీజు అడగవు.",
                        "takeaway": "ప్రభుత్వ వెబ్‌సైట్ చివర ఎల్లప్పుడూ డాట్ జివోవి డాట్ ఇన్ ఉంటుందని గుర్తుంచుకోండి.",
                    },
                ],
                "mistakes_to_avoid": [
                    "పథకం డబ్బు వస్తుందని తెలియని నంబర్లకు 50 లేదా 99 రూపాయలు పంపడం.",
                    "సంక్షేమ ఫారాలలో ఏటీఎం పిన్ లేదా కార్డు రహస్య సంఖ్యలు రాయడం.",
                ],
                "steps": [
                    {
                        "step_number": 1,
                        "title": "వెబ్‌సైట్ చివర .gov.in ఉందో చూడండి",
                        "instruction": "అసలైన ప్రభుత్వ పోర్టల్స్ చివర డాట్ జివోవి డాట్ ఇన్ లేదా డాట్ ఎన్‌ఐసి డాట్ ఇన్ ఉంటుంది. ఇతర లింక్‌లను నమ్మకండి.",
                        "safety_tip": "వివరాలు ఇచ్చే ముందు వెబ్‌సైట్ పేరు స్పెల్లింగ్ సరిగ్గా ఉందో చూడండి.",
                    },
                    {
                        "step_number": 2,
                        "title": "ఉచిత డబ్బు వాట్సాప్ మెసేజ్‌లను నమ్మకండి",
                        "instruction": "వెంటనే ఉచిత డబ్బు లేదా ఫోన్ వస్తుందని వచ్చే వాట్సాప్ సందేశాలు మోసపూరితమైనవి.",
                        "safety_tip": "కొత్త పథకాల గురించి మీ గ్రామ సచివాలయం లేదా మీసేవ కేంద్రంలో అడిగి తెలుసుకోండి.",
                    },
                    {
                        "step_number": 3,
                        "title": "అవసరమైన వివరాలను జాగ్రత్తగా సిద్ధం చేయండి",
                        "instruction": "దరఖాస్తు నింపేటప్పుడు బ్యాంకు ఖాతా సంఖ్య మరియు శాఖ కోడ్ మాత్రమే ఇవ్వండి.",
                        "safety_tip": "ఏ ప్రభుత్వ పథకం ఫారంలోనూ ఏటీఎం పిన్ లేదా కార్డు వెనుక ఉండే సంఖ్యలు ఇవ్వకండి.",
                    },
                    {
                        "step_number": 4,
                        "title": "దరఖాస్తు సంఖ్య భద్రపరుచుకోండి",
                        "instruction": "దరఖాస్తు పూర్తయ్యాక వచ్చే రసీదు సంఖ్యను రాసి ఉంచుకోండి లేదా ఫోటో తీసుకోండి.",
                        "safety_tip": "ఆ సంఖ్యతోనే మీ దరఖాస్తు స్థితిని అధికారిక సైట్‌లో చూసుకోవచ్చు.",
                    },
                    {
                        "step_number": 5,
                        "title": "నకిలీ లింక్‌లపై వెంటనే ఫిర్యాదు చేయండి",
                        "instruction": "పథకం మంజూరు కావాలంటే ముందు డబ్బు కట్టమని ఎవరైనా అడిగితే కట్టకండి.",
                        "safety_tip": "మోసం జరిగితే వెంటనే 1930 కు కాల్ చేయండి.",
                    },
                ],
            },
            "hi": {
                "title": "सरकारी कल्याण पोर्टल",
                "summary": "असली सरकारी वेबसाइट पहचानें और नकली सरकारी योजना लिंक से बचें।",
                "key_rule": "सरकारी योजना का लाभ पाने के लिए कभी भी पहले फीस या बैंक पिन नहीं मांगा जाता।",
                "examples": [
                    {
                        "type": "scam",
                        "title": "असली उदाहरण: नकली '₹6000 किसान बोनस' व्हाट्सऐप लिंक",
                        "scenario": "व्हाट्सऐप पर छोटा लिंक भेजकर कहा जाता है '₹6000 पाने के लिए पहले ₹99 फीस भरें।' असली सरकारी वेबसाइट कभी फीस नहीं मांगती और उनके अंत में हमेशा डॉट जीओवी डॉट इन होता है।",
                        "takeaway": "हमेशा जांचें कि वेबसाइट के अंत में .gov.in या .nic.in लिखा हो।",
                    },
                ],
                "mistakes_to_avoid": [
                    "योजना का पैसा पाने के लालच में अनजान नंबर पर ₹50 या ₹99 भेजना।",
                    "सरकारी योजना फॉर्म में एटीएम पिन या कार्ड के पीछे का गुप्त कोड लिखना।",
                ],
                "steps": [
                    {
                        "step_number": 1,
                        "title": "वेबसाइट के अंत में .gov.in या .nic.in जांचें",
                        "instruction": "असली सरकारी पोर्टल के अंत में हमेशा डॉट जीओवी डॉट इन या डॉट एनआईसी डॉट इन होता है।",
                        "safety_tip": "फॉर्म भरने से पहले वेबसाइट की स्पेलिंग ध्यान से पढ़ें।",
                    },
                    {
                        "step_number": 2,
                        "title": "मुफ्त पैसे वाले व्हाट्सऐप संदेश न खोलें",
                        "instruction": "व्हाट्सऐप पर आने वाले 'तुरंत मुफ्त पैसे पाएं' जैसे संदेश ठगी के लिए होते हैं।",
                        "safety_tip": "नई योजना की पुष्टि अपने ग्राम पंचायत कार्यालय या जनसेवा केंद्र से करें।",
                    },
                    {
                        "step_number": 3,
                        "title": "केवल जरूरी जानकारी ही भरें",
                        "instruction": "आवेदन के समय केवल बैंक खाता संख्या और बैंक कोड की जानकारी सुरक्षित रूप से रखें।",
                        "safety_tip": "किसी भी सरकारी फॉर्म में एटीएम पिन या पासवर्ड कभी न डालें।",
                    },
                    {
                        "step_number": 4,
                        "title": "आवेदन संख्या संभाल कर रखें",
                        "instruction": "फॉर्म जमा करने के बाद मिलने वाले रसीद नंबर का स्क्रीनशॉट लें या लिख लें।",
                        "safety_tip": "इसी नंबर से आप आधिकारिक पोर्टल पर अपना स्टेटस जांच सकते हैं।",
                    },
                    {
                        "step_number": 5,
                        "title": "नकली योजना लिंक की तुरंत शिकायत करें",
                        "instruction": "यदि कोई योजना पास कराने के लिए पैसे मांगे, तो बिल्कुल न भेजें।",
                        "safety_tip": "धोखाधड़ी होने पर तुरंत 1930 पर कॉल करें।",
                    },
                ],
            },
        },
    },
]

STARTER_QUESTIONS = {
    "en": [
        "How do I check if a UPI link is fake?",
        "How do I download a certificate from DigiLocker?",
        "What should I never share on a phone call?",
        "How do I check if a government scheme website is real?",
    ],
    "te": [
        "నకిలీ చెల్లింపు లింక్‌ను ఎలా గుర్తించాలి?",
        "డిజిలాకర్ నుండి ప్రభుత్వ పత్రం ఎలా పొందాలి?",
        "ఫోన్ కాల్‌లో ఎప్పటికీ ఏ వివరాలు చెప్పకూడదు?",
        "ప్రభుత్వ పథకం వెబ్‌సైట్ అసలైనదో కాదో ఎలా చూడాలి?",
    ],
    "hi": [
        "कैसे जांचें कि कोई डिजिटल भुगतान लिंक नकली है?",
        "डिजिलॉकर से प्रमाणपत्र कैसे प्राप्त करें?",
        "फोन कॉल पर क्या कभी नहीं बताना चाहिए?",
        "कैसे पहचानें कि सरकारी योजना की वेबसाइट असली है?",
    ],
}

SCAM_SAMPLES = {
    "en": [
        {
            "key": "fake_kyc_otp",
            "label": "Fake KYC OTP SMS",
            "message": "URGENT: Your SBI Bank account will be BLOCKED tonight due to pending KYC! Click http://sbi-kyc-update-fast.xyz and share the OTP with our officer immediately.",
        },
        {
            "key": "fake_upi_collect",
            "label": "Fake Cashback UPI Request",
            "message": "Congratulations! You won Rs. 4,500 Diwali Cashback. Open PhonePe, tap Accept Request and enter your 6-digit UPI PIN to receive Rs. 4,500 into your bank account.",
        },
        {
            "key": "phishing_welfare",
            "label": "Phishing Welfare Link",
            "message": "PM Kisan Special Bonus Rs. 6000! Last date today. Register at bit.ly/pm-free-bonus-claim and pay Rs. 99 processing fee to get instant transfer.",
        },
        {
            "key": "genuine_bank_alert",
            "label": "Genuine Bank Alert",
            "message": "Dear Customer, Rs. 450.00 debited from A/c XX4821 on 06-12-26 via UPI Ref 634011229845. If not done by you, call your bank's official toll-free number or 1930.",
        },
    ],
    "te": [
        {
            "key": "fake_kyc_otp",
            "label": "నకిలీ బ్యాంకు KYC సందేశం",
            "message": "అత్యవసరం: వివరాలు పూర్తి చేయకపోతే ఈ రాత్రి మీ బ్యాంకు ఖాతా బ్లాక్ అవుతుంది! వెంటనే http://sbi-kyc-update-fast.xyz లింక్ నొక్కి మా అధికారికి మీ ఫోన్‌కు వచ్చిన కోడ్ చెప్పండి.",
        },
        {
            "key": "fake_upi_collect",
            "label": "నకిలీ క్యాష్‌బ్యాక్ డబ్బు అభ్యర్థన",
            "message": "అభినందనలు! మీకు రూ. 4,500 క్యాష్‌బ్యాక్ వచ్చింది. ఫోన్‌పే లో వచ్చిన అభ్యర్థనను అంగీకరించి, మీ రహస్య పిన్ ఎంటర్ చేస్తే డబ్బులు మీ ఖాతాలోకి వస్తాయి.",
        },
        {
            "key": "phishing_welfare",
            "label": "నకిలీ ప్రభుత్వ పథకం లింక్",
            "message": "రైతు బోనస్ రూ. 6000 ఉచితంగా పొందండి! ఈ రోజే చివరి తేదీ. bit.ly/pm-free-bonus-claim లో నమోదు చేసుకుని రూ. 99 ఫీజు కట్టండి.",
        },
        {
            "key": "genuine_bank_alert",
            "label": "అసలైన బ్యాంకు లావాదేవీ సమాచారం",
            "message": "ప్రియమైన ఖాతాదారులారా, మీ ఖాతా XX4821 నుండి 06-12-26న లావాదేవీ సంఖ్య 634011229845 ద్వారా రూ. 450 డెబిట్ అయింది. మీరు చేయకపోతే 1930 కు కాల్ చేయండి.",
        },
    ],
    "hi": [
        {
            "key": "fake_kyc_otp",
            "label": "नकली बैंक KYC संदेश",
            "message": "जरूरी सूचना: केवाईसी न होने पर आज रात आपका बैंक खाता बंद हो जाएगा! तुरंत http://sbi-kyc-update-fast.xyz पर क्लिक करें और अधिकारी को फोन पर आया कोड बताएं।",
        },
        {
            "key": "fake_upi_collect",
            "label": "नकली कैशबैक पिन अनुरोध",
            "message": "बधाई हो! आपको ₹4,500 का कैशबैक मिला है। ऐप में जाकर अनुरोध स्वीकार करें और पैसे पाने के लिए अपना 6 अंकों का गुप्त पिन डालें।",
        },
        {
            "key": "phishing_welfare",
            "label": "नकली सरकारी योजना लिंक",
            "message": "किसान सहायता ₹6000 विशेष बोनस! आज आखिरी तारीख है। bit.ly/pm-free-bonus-claim पर फॉर्म भरें और ₹99 प्रोसेसिंग फीस भरकर तुरंत पैसे पाएं।",
        },
        {
            "key": "genuine_bank_alert",
            "label": "असली बैंक सूचना संदेश",
            "message": "प्रिय ग्राहक, आपके खाते XX4821 से 06-12-26 को संदर्भ संख्या 634011229845 द्वारा ₹450 डेबिट हुए हैं। यदि यह आपने नहीं किया, तो बैंक या 1930 पर कॉल करें।",
        },
    ],
}
