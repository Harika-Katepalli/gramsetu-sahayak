import { useEffect, useState } from "react";
import {
  AlertTriangle,
  BookOpenCheck,
  CheckCircle2,
  Fingerprint,
  FolderCheck,
  IndianRupee,
  Landmark,
  ShieldAlert,
  Sparkles,
  Volume2,
  VolumeX,
} from "lucide-react";
import { api } from "../services/api";

const ICON_MAP = {
  "indian-rupee": IndianRupee,
  fingerprint: Fingerprint,
  "folder-check": FolderCheck,
  landmark: Landmark,
};

export default function LearnTab({
  language,
  sessionId,
  t,
  speech,
  onSummaryUpdate,
}) {
  const [walkthroughs, setWalkthroughs] = useState([]);
  const [selectedId, setSelectedId] = useState("upi-payments");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let active = true;
    setLoading(true);
    api
      .getWalkthroughs(language, sessionId)
      .then((res) => {
        if (!active) return;
        const list = res.walkthroughs || [];
        setWalkthroughs(list);
        if (list.length > 0 && !list.some((w) => w.id === selectedId)) {
          setSelectedId(list[0].id);
        }
        setError("");
      })
      .catch((err) => {
        if (active) setError(err.message || "Could not load guides.");
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, [language, sessionId]);

  const activeModule =
    walkthroughs.find((item) => item.id === selectedId) || walkthroughs[0];

  const handleToggleStep = async (walkthroughId, stepNumber, nextCompleted) => {
    setWalkthroughs((prev) =>
      prev.map((mod) => {
        if (mod.id !== walkthroughId) return mod;
        const updatedSteps = mod.steps.map((s) =>
          s.step_number === stepNumber ? { ...s, completed: nextCompleted } : s
        );
        return {
          ...mod,
          steps: updatedSteps,
          completed_count: updatedSteps.filter((s) => s.completed).length,
        };
      })
    );

    try {
      const res = await api.setStepProgress(
        sessionId,
        walkthroughId,
        stepNumber,
        nextCompleted
      );
      if (res.summary && onSummaryUpdate) {
        onSummaryUpdate(res.summary);
      }
    } catch (err) {
      setError(err.message || "Failed to save step progress.");
    }
  };

  const handleListen = (text) => {
    if (speech.isSpeaking || speech.isLoadingAudio) {
      speech.stopSpeaking();
    } else {
      speech.speak(text);
    }
  };

  return (
    <div style={{ display: "flex", flexDirection: "column", gap: "14px" }}>
      <section className="card">
        <h2 className="section-title">
          <BookOpenCheck size={24} color="#0f766e" />
          {t.title}
        </h2>
        <p className="section-desc">{t.subtitle}</p>

        {loading && <p className="notice-muted">Loading...</p>}
        {error && <p className="field-error">{error}</p>}

        <div className="module-tabs">
          {walkthroughs.map((mod) => {
            const Icon = ICON_MAP[mod.icon] || BookOpenCheck;
            return (
              <button
                key={mod.id}
                type="button"
                className={`module-tab-btn ${mod.id === activeModule?.id ? "active" : ""}`}
                onClick={() => setSelectedId(mod.id)}
              >
                <span style={{ display: "flex", alignItems: "center", gap: 6 }}>
                  <Icon size={18} />
                  <span>
                    {mod.completed_count}/{mod.total_steps}
                  </span>
                </span>
                <span>{mod.title}</span>
              </button>
            );
          })}
        </div>
      </section>

      {activeModule && (
        <section className="card" style={{ display: "flex", flexDirection: "column", gap: "12px" }}>
          <div>
            <h3 className="section-title" style={{ fontSize: "1.12rem" }}>
              {activeModule.title}
            </h3>
            <p className="section-desc" style={{ marginBottom: 8 }}>
              {activeModule.summary}
            </p>
            <div className="safety-tip-box">
              <ShieldAlert size={16} style={{ verticalAlign: "text-bottom", marginRight: 6 }} />
              {activeModule.key_rule}
            </div>
            {speech.ttsError && <p className="field-error">{speech.ttsError}</p>}
          </div>

          {/* Realistic Examples Section */}
          {(activeModule.examples || []).length > 0 && (
            <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
              <div style={{ fontWeight: 800, fontSize: "0.95rem", display: "flex", alignItems: "center", gap: 6 }}>
                <Sparkles size={18} color="#0f766e" />
                {t.examplesTitle}
              </div>
              {activeModule.examples.map((ex, idx) => {
                const isScam = ex.type === "scam";
                return (
                  <div key={idx} className={`example-card ${isScam ? "scam" : "safe"}`}>
                    <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", gap: 8 }}>
                      <span className={`example-badge ${isScam ? "scam" : "safe"}`}>
                        {isScam ? t.scamExampleBadge : t.safeExampleBadge}
                      </span>
                      <button
                        type="button"
                        className="speak-btn"
                        style={{ minHeight: 34, padding: "4px 10px", fontSize: "0.8rem" }}
                        onClick={() => handleListen(`${ex.title}. ${ex.scenario}. ${ex.takeaway}`)}
                      >
                        {speech.isSpeaking ? <VolumeX size={14} /> : <Volume2 size={14} />}
                        {t.readStep}
                      </button>
                    </div>
                    <div style={{ fontWeight: 800, marginBottom: 4 }}>{ex.title}</div>
                    <div style={{ fontSize: "0.92rem", color: "#1e293b", marginBottom: 6 }}>
                      {ex.scenario}
                    </div>
                    <div style={{ fontSize: "0.86rem", fontWeight: 700, color: isScam ? "#991b1b" : "#14532d" }}>
                      {t.takeawayLabel}: {ex.takeaway}
                    </div>
                  </div>
                );
              })}
            </div>
          )}

          {/* Numbered Steps */}
          {activeModule.steps.map((step) => (
            <div
              key={step.step_number}
              className={`step-card ${step.completed ? "done" : ""}`}
            >
              <div className="step-top">
                <input
                  type="checkbox"
                  className="step-checkbox"
                  checked={Boolean(step.completed)}
                  onChange={(e) =>
                    handleToggleStep(
                      activeModule.id,
                      step.step_number,
                      e.target.checked
                    )
                  }
                  aria-label={`${t.stepWord} ${step.step_number}: ${step.title}`}
                />
                <div style={{ flex: 1 }}>
                  <span className="step-num">
                    {t.stepWord} {step.step_number}
                    {step.completed ? ` • ${t.completedBadge}` : ""}
                  </span>
                  <div style={{ fontWeight: 800, fontSize: "1rem", marginBottom: 4 }}>
                    {step.title}
                  </div>
                  <div style={{ fontSize: "0.94rem", color: "#334155" }}>
                    {step.instruction}
                  </div>
                </div>
              </div>

              <div
                style={{
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "space-between",
                  gap: 8,
                  flexWrap: "wrap",
                  paddingTop: 6,
                  borderTop: "1px dashed #cbd5e1",
                }}
              >
                <span style={{ fontSize: "0.85rem", fontWeight: 700, color: "#92400e" }}>
                  {t.safetyTip}: {step.safety_tip}
                </span>

                <button
                  type="button"
                  className="speak-btn"
                  onClick={() =>
                    handleListen(`${step.title}. ${step.instruction}. ${step.safety_tip}`)
                  }
                >
                  <Volume2 size={16} />
                  {t.readStep}
                </button>
              </div>
            </div>
          ))}

          {/* Common Mistakes to Avoid */}
          {(activeModule.mistakes_to_avoid || []).length > 0 && (
            <div className="mistakes-box">
              <div style={{ fontWeight: 800, color: "#92400e", display: "flex", alignItems: "center", gap: 6, marginBottom: 6 }}>
                <AlertTriangle size={18} />
                {t.mistakesTitle}
              </div>
              <ul className="list-clean" style={{ fontSize: "0.9rem", color: "#78350f" }}>
                {activeModule.mistakes_to_avoid.map((mistake, idx) => (
                  <li key={idx}>{mistake}</li>
                ))}
              </ul>
            </div>
          )}

          {activeModule.completed_count === activeModule.total_steps && (
            <div className="result-banner pass" style={{ display: "flex", alignItems: "center", gap: 8 }}>
              <CheckCircle2 size={20} />
              <span>
                {activeModule.title}: {activeModule.completed_count}/{activeModule.total_steps}{" "}
                {t.completedBadge}!
              </span>
            </div>
          )}
        </section>
      )}
    </div>
  );
}
