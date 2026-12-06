/**
 * Browser Web Speech API hook for dynamic multilingual voice input (STT)
 * and voice output (TTS) with native-voice detection + backend /api/tts MP3 fallback.
 */

import { useCallback, useEffect, useRef, useState } from "react";
import { api } from "../services/api";

const SPEECH_LOCALE = {
  en: "en-IN",
  te: "te-IN",
  hi: "hi-IN",
};

const STT_ERRORS = {
  en: {
    "not-allowed": "Microphone permission denied. Please allow mic access in browser settings or type/tap a prompt below.",
    "service-not-allowed": "Speech service blocked by browser. Please type your question or tap a quick prompt.",
    "no-speech": "No speech heard. Please tap Speak and talk clearly near the microphone.",
    "audio-capture": "No microphone detected on this device. Please type or use a quick prompt below.",
    network: "Voice recognition needs an internet connection. Please check your connection or type below.",
    unsupported: "Voice input is not supported in this browser; please type or tap a quick prompt.",
    generic: "Voice capture interrupted. Please try speaking again or type your text.",
  },
  te: {
    "not-allowed": "మైక్రోఫోన్ అనుమతి నిరాకరించబడింది. బ్రౌజర్ సెట్టింగ్స్‌లో అనుమతి ఇవ్వండి లేదా కింద టైప్ చేయండి.",
    "service-not-allowed": "వాయిస్ సేవకు అనుమతి లేదు. దయచేసి టైప్ చేయండి లేదా నమూనా ప్రశ్నను ఎంచుకోండి.",
    "no-speech": "మాటలు వినిపించలేదు. మళ్ళీ 'మాట్లాడండి' నొక్కి మైక్ దగ్గర స్పష్టంగా మాట్లాడండి.",
    "audio-capture": "మీ ఫోన్ లేదా కంప్యూటర్‌లో మైక్రోఫోన్ గుర్తించబడలేదు. దయచేసి టైప్ చేయండి.",
    network: "వాయిస్ గుర్తింపుకు ఇంటర్నెట్ అవసరం. ఇంటర్నెట్ తనిఖీ చేయండి లేదా టైప్ చేయండి.",
    unsupported: "ఈ బ్రౌజర్‌లో వాయిస్ ఇన్‌పుట్ లేదు; దయచేసి టైప్ చేయండి లేదా నమూనా ప్రశ్నను ఎంచుకోండి.",
    generic: "వాయిస్ తీసుకోవడంలో అంతరాయం కలిగింది. మళ్ళీ ప్రయత్నించండి లేదా టైప్ చేయండి.",
  },
  hi: {
    "not-allowed": "माइक्रोफ़ोन की अनुमति नहीं मिली। कृपया ब्राउज़र में माइक की अनुमति दें या नीचे टाइप करें।",
    "service-not-allowed": "वॉइस सेवा अवरुद्ध है। कृपया अपना संदेश टाइप करें या नीचे सैंपल चुनें।",
    "no-speech": "कोई आवाज़ सुनाई नहीं दी। कृपया फिर से 'बोलें' दबाकर माइक के पास साफ बोलें।",
    "audio-capture": "इस डिवाइस में माइक्रोफ़ोन नहीं मिला। कृपया टाइप करें या नीचे दिए विकल्प चुनें।",
    network: "आवाज़ पहचानने के लिए इंटरनेट ज़रूरी है। कृपया कनेक्शन जांचें या टाइप करें।",
    unsupported: "इस ब्राउज़र में वॉइस इनपुट उपलब्ध नहीं है; कृपया टाइप करें।",
    generic: "आवाज़ रिकॉर्ड नहीं हो सकी। कृपया दोबारा बोलें या टाइप करें।",
  },
};

const TTS_MESSAGES = {
  en: {
    unavailable: "No matching voice installed and audio server is unreachable. Please read the text on screen.",
  },
  te: {
    unavailable: "తెలుగు వాయిస్ అందుబాటులో లేదు మరియు ఆడియో సర్వర్ కనెక్ట్ కాలేదు. దయచేసి స్క్రీన్‌పై ఉన్న సమాచారాన్ని చదవండి.",
  },
  hi: {
    unavailable: "हिंदी आवाज़ उपलब्ध नहीं है और ऑडियो सर्वर से संपर्क नहीं हो सका। कृपया स्क्रीन पर लिखा पढ़ें।",
  },
};

export function useSpeech(language) {
  const [isListening, setIsListening] = useState(false);
  const [isSpeaking, setIsSpeaking] = useState(false);
  const [isLoadingAudio, setIsLoadingAudio] = useState(false);
  const [micError, setMicError] = useState("");
  const [ttsError, setTtsError] = useState("");
  const [voices, setVoices] = useState([]);

  const recognitionRef = useRef(null);
  const audioRef = useRef(null);
  const audioUrlRef = useRef(null);

  const SpeechRecognition =
    typeof window !== "undefined"
      ? window.SpeechRecognition || window.webkitSpeechRecognition
      : null;

  const sttSupported = Boolean(SpeechRecognition);
  const ttsSupported = typeof window !== "undefined" && "speechSynthesis" in window;

  useEffect(() => {
    if (!ttsSupported) return;
    const loadVoices = () => {
      const list = window.speechSynthesis.getVoices() || [];
      setVoices(list);
    };
    loadVoices();
    window.speechSynthesis.addEventListener("voiceschanged", loadVoices);
    return () => {
      window.speechSynthesis.removeEventListener("voiceschanged", loadVoices);
    };
  }, [ttsSupported]);

  const cleanupAudio = useCallback(() => {
    if (audioRef.current) {
      audioRef.current.pause();
      audioRef.current.src = "";
      audioRef.current = null;
    }
    if (audioUrlRef.current) {
      URL.revokeObjectURL(audioUrlRef.current);
      audioUrlRef.current = null;
    }
  }, []);

  useEffect(() => {
    setMicError("");
    setTtsError("");
  }, [language]);

  useEffect(() => {
    return () => {
      if (recognitionRef.current) {
        try {
          recognitionRef.current.stop();
        } catch {
          // Ignore cleanup errors
        }
      }
      if (ttsSupported) {
        window.speechSynthesis.cancel();
      }
      cleanupAudio();
    };
  }, [cleanupAudio, ttsSupported]);

  const findNativeVoice = useCallback(
    (langCode) => {
      const available =
        voices.length > 0
          ? voices
          : ttsSupported
          ? window.speechSynthesis.getVoices() || []
          : [];
      const targetLocale = (SPEECH_LOCALE[langCode] || "en-IN").toLowerCase();
      const shortLang = langCode.toLowerCase();

      return (
        available.find((v) => v.lang.toLowerCase() === targetLocale) ||
        available.find((v) => v.lang.toLowerCase().startsWith(`${shortLang}-`)) ||
        available.find((v) => v.lang.toLowerCase() === shortLang) ||
        null
      );
    },
    [ttsSupported, voices]
  );

  const hasNativeVoice = Boolean(findNativeVoice(language));

  const stopListening = useCallback(() => {
    if (recognitionRef.current) {
      try {
        recognitionRef.current.stop();
      } catch {
        // Ignore stop errors
      }
    }
    setIsListening(false);
  }, []);

  const startListening = useCallback(
    (onTranscript) => {
      const errorCopy = STT_ERRORS[language] || STT_ERRORS.en;
      if (!SpeechRecognition) {
        setMicError(errorCopy.unsupported);
        return;
      }
      setMicError("");
      try {
        const recognition = new SpeechRecognition();
        recognition.lang = SPEECH_LOCALE[language] || "en-IN";
        recognition.interimResults = false;
        recognition.maxAlternatives = 1;

        recognition.onstart = () => setIsListening(true);
        recognition.onend = () => setIsListening(false);
        recognition.onerror = (event) => {
          setIsListening(false);
          if (event.error === "aborted") return;
          setMicError(errorCopy[event.error] || errorCopy.generic);
        };
        recognition.onresult = (event) => {
          const text = event.results?.[0]?.[0]?.transcript || "";
          if (text && onTranscript) {
            onTranscript(text);
          }
        };

        recognitionRef.current = recognition;
        recognition.start();
      } catch {
        setIsListening(false);
        setMicError(errorCopy.generic);
      }
    },
    [SpeechRecognition, language]
  );

  const stopSpeaking = useCallback(() => {
    if (ttsSupported) {
      window.speechSynthesis.cancel();
    }
    cleanupAudio();
    setIsLoadingAudio(false);
    setIsSpeaking(false);
  }, [cleanupAudio, ttsSupported]);

  const speak = useCallback(
    async (text) => {
      if (!text) return false;
      stopSpeaking();
      setTtsError("");

      const nativeVoice = findNativeVoice(language);
      if (ttsSupported && nativeVoice) {
        const utterance = new SpeechSynthesisUtterance(text);
        utterance.voice = nativeVoice;
        utterance.lang = SPEECH_LOCALE[language] || nativeVoice.lang;
        utterance.rate = 0.92;
        utterance.onstart = () => setIsSpeaking(true);
        utterance.onend = () => setIsSpeaking(false);
        utterance.onerror = () => setIsSpeaking(false);
        window.speechSynthesis.speak(utterance);
        return true;
      }

      // Automatic backend TTS MP3 fallback when no native te-IN / hi-IN / en-IN voice is installed
      setIsLoadingAudio(true);
      try {
        const audioBlob = await api.synthesizeSpeech(text, language);
        const url = URL.createObjectURL(audioBlob);
        audioUrlRef.current = url;
        const audio = new Audio(url);
        audioRef.current = audio;

        audio.onplay = () => {
          setIsLoadingAudio(false);
          setIsSpeaking(true);
        };
        audio.onended = () => {
          setIsSpeaking(false);
          cleanupAudio();
        };
        audio.onerror = () => {
          setIsLoadingAudio(false);
          setIsSpeaking(false);
          setTtsError((TTS_MESSAGES[language] || TTS_MESSAGES.en).unavailable);
          cleanupAudio();
        };

        await audio.play();
        return true;
      } catch {
        setIsLoadingAudio(false);
        setIsSpeaking(false);
        setTtsError((TTS_MESSAGES[language] || TTS_MESSAGES.en).unavailable);
        return false;
      }
    },
    [cleanupAudio, findNativeVoice, language, stopSpeaking, ttsSupported]
  );

  return {
    sttSupported,
    ttsSupported: true, // Supported via native voice OR /api/tts MP3 fallback
    hasNativeVoice,
    speechLocale: SPEECH_LOCALE[language] || "en-IN",
    isListening,
    isSpeaking,
    isLoadingAudio,
    micError,
    ttsError,
    startListening,
    stopListening,
    speak,
    stopSpeaking,
  };
}
