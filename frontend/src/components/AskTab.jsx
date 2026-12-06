import { useEffect, useState } from "react";
import {
  ChevronRight,
  MessageCircleQuestion,
  Mic,
  MicOff,
  Send,
  ShieldAlert,
  Volume2,
  VolumeX,
} from "lucide-react";
import { api } from "../services/api";

export default function AskTab({ language, sessionId, t, speech }) {
  const [starters, setStarters] = useState([]);
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState(null);

  useEffect(() => {
    let active = true;
    api
      .getStarters(language)
      .then((res) => {
        if (active) setStarters(res.starters || []);
      })
      .catch(() => {
        if (active) setStarters([]);
      });
    return () => {
      active = false;
    };
  }, [language]);

  const handleAsk = async (queryText) => {
    const clean = (queryText ?? question).trim();
    if (!clean) return;
    setQuestion(clean);
    setLoading(true);
    setError("");
    try {
      const response = await api.askAssistant(clean, language, sessionId);
      setResult(response);
    } catch (err) {
      setError(err.message || "Unable to reach assistant.");
    } finally {
      setLoading(false);
    }
  };

  const handleMicToggle = () => {
    if (speech.isListening) {
      speech.stopListening();
    } else {
      speech.startListening((transcript) => {
        setQuestion(transcript);
        handleAsk(transcript);
      });
    }
  };

  const handleReadAloud = () => {
    if (!result) return;
    if (speech.isSpeaking || speech.isLoadingAudio) {
      speech.stopSpeaking();
      return;
    }
    const textToSpeak = `${result.answer}. ${t.safetyTipLabel}: ${result.safety_tip || ""}`;
    speech.speak(textToSpeak);
  };

  return (
    <div style={{ display: "flex", flexDirection: "column", gap: "14px" }}>
      <section className="card">
        <h2 className="section-title">
          <MessageCircleQuestion size={24} color="#0f766e" />
          {t.title}
        </h2>
        <p className="section-desc">{t.subtitle}</p>

        <textarea
          rows={3}
          className="input-area"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder={t.placeholder}
          aria-label={t.placeholder}
        />

        <div className="input-actions">
          <button
            type="button"
            className={`secondary-btn ${speech.isListening ? "recording" : ""}`}
            onClick={handleMicToggle}
            aria-label={t.speakBtn}
          >
            {speech.isListening ? <MicOff size={20} /> : <Mic size={20} />}
            {speech.isListening ? t.listening : t.speakBtn}
          </button>

          <button
            type="button"
            className="primary-btn"
            onClick={() => handleAsk()}
            disabled={loading || !question.trim()}
          >
            <Send size={20} />
            {loading ? t.asking : t.askBtn}
          </button>
        </div>

        <p className="notice-muted">
          {speech.sttSupported ? t.voiceModeHint : t.micUnsupported}
        </p>
        {speech.micError && <p className="field-error">{speech.micError}</p>}
        {error && <p className="field-error">{error}</p>}
      </section>

      {result && (
        <section className="answer-box" aria-live="polite">
          <div className="answer-header">
            <strong>{t.answerLabel}</strong>
            <button type="button" className="speak-btn" onClick={handleReadAloud}>
              {speech.isSpeaking || speech.isLoadingAudio ? (
                <VolumeX size={18} />
              ) : (
                <Volume2 size={18} />
              )}
              {speech.isLoadingAudio
                ? t.loadingAudio
                : speech.isSpeaking
                ? t.stopAudio
                : t.readAloud}
            </button>
          </div>

          {speech.ttsError && <p className="field-error">{speech.ttsError}</p>}
          <p className="answer-text">{result.answer}</p>

          {result.safety_tip && (
            <div className="safety-tip-box">
              <ShieldAlert size={16} style={{ verticalAlign: "text-bottom", marginRight: 6 }} />
              {t.safetyTipLabel}: {result.safety_tip}
            </div>
          )}
        </section>
      )}

      <section className="card">
        <h3 className="section-title" style={{ fontSize: "1.02rem" }}>
          {t.starterTitle}
        </h3>
        <div className="chip-list">
          {starters.map((chip) => (
            <button
              key={chip}
              type="button"
              className="starter-chip"
              onClick={() => handleAsk(chip)}
            >
              <span>{chip}</span>
              <ChevronRight size={20} style={{ flexShrink: 0 }} />
            </button>
          ))}
        </div>
      </section>
    </div>
  );
}
