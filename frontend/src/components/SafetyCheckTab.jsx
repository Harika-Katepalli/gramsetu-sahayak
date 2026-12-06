import { useEffect, useState } from "react";
import {
  AlertOctagon,
  AlertTriangle,
  Mic,
  MicOff,
  PhoneCall,
  SearchCheck,
  ShieldAlert,
  ShieldCheck,
  Volume2,
  VolumeX,
} from "lucide-react";
import { api } from "../services/api";

function getRiskTone(riskLevel) {
  if (riskLevel === "HIGH RISK - SCAM") return "high";
  if (riskLevel === "CAUTION") return "caution";
  return "safe";
}

export default function SafetyCheckTab({
  language,
  sessionId,
  t,
  speech,
  onSummaryUpdate,
}) {
  const [samples, setSamples] = useState([]);
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState(null);

  useEffect(() => {
    let active = true;
    api
      .getScamSamples(language)
      .then((res) => {
        if (active) setSamples(res.samples || []);
      })
      .catch(() => {
        if (active) setSamples([]);
      });
    return () => {
      active = false;
    };
  }, [language]);

  const runCheck = async (textToCheck) => {
    const clean = (textToCheck ?? message).trim();
    if (!clean) return;
    setMessage(clean);
    setLoading(true);
    setError("");
    try {
      const res = await api.checkScam(clean, language, sessionId);
      setResult(res);
      if (res.summary && onSummaryUpdate) onSummaryUpdate(res.summary);
    } catch (err) {
      setError(err.message || "Could not analyze message.");
    } finally {
      setLoading(false);
    }
  };

  const handleMicToggle = () => {
    if (speech.isListening) {
      speech.stopListening();
    } else {
      speech.startListening((transcript) => {
        setMessage(transcript);
        runCheck(transcript);
      });
    }
  };

  const handleReadVerdict = () => {
    if (!result) return;
    if (speech.isSpeaking || speech.isLoadingAudio) {
      speech.stopSpeaking();
      return;
    }
    const textToSpeak =
      result.spoken_summary ||
      `${result.spoken_verdict || result.risk_level}. ${result.explanation}. ${(result.action_steps || []).join(". ")}`;
    speech.speak(textToSpeak);
  };

  const tone = result ? getRiskTone(result.risk_level) : "safe";
  const VerdictIcon =
    tone === "high"
      ? AlertOctagon
      : tone === "caution"
      ? AlertTriangle
      : ShieldCheck;

  return (
    <div style={{ display: "flex", flexDirection: "column", gap: "14px" }}>
      <section className="card">
        <h2 className="section-title">
          <ShieldAlert size={24} color="#b91c1c" />
          {t.title}
        </h2>
        <p className="section-desc">{t.subtitle}</p>

        <div style={{ fontWeight: 700, fontSize: "0.9rem", marginBottom: 8 }}>
          {t.samplesTitle}
        </div>
        <div className="sample-grid">
          {samples.map((sample) => (
            <button
              key={sample.key}
              type="button"
              className="sample-btn"
              onClick={() => runCheck(sample.message)}
            >
              {sample.label}
            </button>
          ))}
        </div>

        <textarea
          rows={4}
          className="input-area"
          value={message}
          onChange={(e) => setMessage(e.target.value)}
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
            onClick={() => runCheck()}
            disabled={loading || !message.trim()}
          >
            <SearchCheck size={20} />
            {loading ? t.checking : t.checkBtn}
          </button>
        </div>

        {speech.micError && (
          <div style={{ marginTop: 8 }}>
            <p className="field-error" style={{ margin: "0 0 6px" }}>
              {speech.micError}
            </p>
            <div style={{ fontSize: "0.84rem", fontWeight: 700, marginBottom: 6 }}>
              {t.voiceSamplesTitle}:
            </div>
            <div className="chip-list">
              {(t.voiceSamples || []).map((sampleText) => (
                <button
                  key={sampleText}
                  type="button"
                  className="starter-chip"
                  style={{ minHeight: 42, fontSize: "0.86rem" }}
                  onClick={() => runCheck(sampleText)}
                >
                  {sampleText}
                </button>
              ))}
            </div>
          </div>
        )}

        {error && <p className="field-error">{error}</p>}
      </section>

      {result && (
        <section className={`verdict-card ${tone}`} aria-live="polite">
          <div
            style={{
              display: "flex",
              alignItems: "center",
              justifyContent: "space-between",
              gap: 8,
              flexWrap: "wrap",
            }}
          >
            <span className={`verdict-pill ${tone}`}>
              <VerdictIcon size={20} />
              {result.risk_level}
            </span>

            <button type="button" className="speak-btn" onClick={handleReadVerdict}>
              {speech.isSpeaking || speech.isLoadingAudio ? (
                <VolumeX size={16} />
              ) : (
                <Volume2 size={16} />
              )}
              {speech.isLoadingAudio
                ? t.loadingAudio
                : speech.isSpeaking
                ? t.stopAudio
                : t.readVerdict}
            </button>
          </div>

          {speech.ttsError && <p className="field-error">{speech.ttsError}</p>}

          <p style={{ margin: "0 0 12px", fontWeight: 700 }}>{result.explanation}</p>

          <div style={{ marginBottom: 12 }}>
            <strong>{t.redFlagsTitle}:</strong>
            <ul className="list-clean">
              {(result.red_flags || []).map((flag, idx) => (
                <li key={idx}>{flag}</li>
              ))}
            </ul>
          </div>

          <div>
            <strong>{t.actionsTitle}:</strong>
            <ul className="list-clean">
              {(result.action_steps || []).map((step, idx) => (
                <li key={idx}>{step}</li>
              ))}
            </ul>
          </div>

          <div className="helpline-box">
            <span style={{ display: "flex", alignItems: "center", gap: 8 }}>
              <PhoneCall size={20} color="#fde047" />
              {t.helplineLabel}
            </span>
            <span className="helpline-num">{result.helpline || "1930"}</span>
          </div>
        </section>
      )}
    </div>
  );
}
