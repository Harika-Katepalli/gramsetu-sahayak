import { useEffect, useState } from "react";
import {
  BookOpenCheck,
  FlaskConical,
  MessageCircleQuestion,
  ShieldAlert,
  ShieldCheck,
} from "lucide-react";
import { UI_TEXT } from "./i18n/translations";
import { useSpeech } from "./hooks/useSpeech";
import { api } from "./services/api";
import ProgressFeedbackBar from "./components/ProgressFeedbackBar";
import AskTab from "./components/AskTab";
import LearnTab from "./components/LearnTab";
import PracticeTab from "./components/PracticeTab";
import SafetyCheckTab from "./components/SafetyCheckTab";

const LANGUAGES = [
  { code: "en", label: "English" },
  { code: "te", label: "తెలుగు" },
  { code: "hi", label: "हिंदी" },
];

function getOrCreateSessionId() {
  const key = "gramsetu_session_id";
  const existing = window.localStorage.getItem(key);
  if (existing) return existing;
  const fresh = `user-${Math.random().toString(36).slice(2, 10)}`;
  window.localStorage.setItem(key, fresh);
  return fresh;
}

export default function App() {
  const [language, setLanguage] = useState("en");
  const [activeTab, setActiveTab] = useState("ask");
  const [sessionId] = useState(() => getOrCreateSessionId());
  const [aiMode, setAiMode] = useState("smart_fallback");
  const [summary, setSummary] = useState(null);
  const [feedbackSubmitted, setFeedbackSubmitted] = useState("");

  const t = UI_TEXT[language] || UI_TEXT.en;
  const speech = useSpeech(language);

  useEffect(() => {
    api
      .getHealth()
      .then((res) => setAiMode(res.ai_mode || "smart_fallback"))
      .catch(() => {});

    api
      .getProgressSummary(sessionId)
      .then((res) => setSummary(res))
      .catch(() => {});
  }, [sessionId]);

  const handleSubmitFeedback = async (rating) => {
    try {
      const res = await api.submitFeedback(sessionId, activeTab, rating, language);
      setFeedbackSubmitted(rating);
      if (res.summary) setSummary(res.summary);
    } catch {
      // Keep UI smooth if backend is momentarily unreachable
    }
  };

  return (
    <div className="app-frame">
      <header className="top-header">
        <div className="header-row">
          <div className="brand-block">
            <div className="brand-icon" aria-hidden="true">
              <ShieldCheck size={24} color="#ffffff" />
            </div>
            <div>
              <h1 className="brand-title">{t.appTitle}</h1>
              <p className="brand-subtitle">{t.appSubtitle}</p>
            </div>
          </div>
          <span className="ai-pill">
            {aiMode === "gemini" ? t.aiModeGemini : t.aiModeFallback}
          </span>
        </div>

        <div className="lang-switcher" role="group" aria-label="Language selector">
          {LANGUAGES.map((lang) => (
            <button
              key={lang.code}
              type="button"
              className={`lang-btn ${language === lang.code ? "active" : ""}`}
              onClick={() => {
                speech.stopSpeaking();
                setLanguage(lang.code);
              }}
            >
              {lang.label}
            </button>
          ))}
        </div>
      </header>

      <main className="main-content">
        <ProgressFeedbackBar
          t={t.tracker}
          summary={summary}
          feedbackSubmitted={feedbackSubmitted}
          onSubmitFeedback={handleSubmitFeedback}
        />

        {activeTab === "ask" && (
          <AskTab
            language={language}
            sessionId={sessionId}
            t={t.ask}
            speech={speech}
          />
        )}
        {activeTab === "learn" && (
          <LearnTab
            language={language}
            sessionId={sessionId}
            t={t.learn}
            speech={speech}
            onSummaryUpdate={setSummary}
          />
        )}
        {activeTab === "practice" && (
          <PracticeTab
            language={language}
            sessionId={sessionId}
            t={t.practice}
            onSummaryUpdate={setSummary}
          />
        )}
        {activeTab === "safety" && (
          <SafetyCheckTab
            language={language}
            sessionId={sessionId}
            t={t.safety}
            speech={speech}
            onSummaryUpdate={setSummary}
          />
        )}
      </main>

      <nav className="bottom-nav" aria-label="Main navigation">
        <button
          type="button"
          className={`nav-btn ${activeTab === "ask" ? "active" : ""}`}
          onClick={() => setActiveTab("ask")}
        >
          <MessageCircleQuestion size={24} />
          <span>{t.nav.ask}</span>
        </button>
        <button
          type="button"
          className={`nav-btn ${activeTab === "learn" ? "active" : ""}`}
          onClick={() => setActiveTab("learn")}
        >
          <BookOpenCheck size={24} />
          <span>{t.nav.learn}</span>
        </button>
        <button
          type="button"
          className={`nav-btn ${activeTab === "practice" ? "active" : ""}`}
          onClick={() => setActiveTab("practice")}
        >
          <FlaskConical size={24} />
          <span>{t.nav.practice}</span>
        </button>
        <button
          type="button"
          className={`nav-btn ${activeTab === "safety" ? "active" : ""}`}
          onClick={() => setActiveTab("safety")}
        >
          <ShieldAlert size={24} />
          <span>{t.nav.safety}</span>
        </button>
      </nav>
    </div>
  );
}
