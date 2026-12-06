import { Award, ThumbsDown, ThumbsUp } from "lucide-react";

export default function ProgressFeedbackBar({
  t,
  summary,
  feedbackSubmitted,
  onSubmitFeedback,
}) {
  const percent = summary?.completion_percent ?? 0;
  const completedSteps = summary?.completed_steps ?? 0;
  const totalSteps = summary?.total_steps ?? 20;
  const sandboxPassed = summary?.sandbox_passed ?? 0;
  const scamChecks = summary?.scam_checks_run ?? 0;
  const helpfulCount = summary?.helpful_count ?? 0;

  return (
    <section className="tracker-card" aria-label="Learning progress and feedback">
      <div className="tracker-top">
        <span className="tracker-badge">
          <Award size={16} />
          {t.badge}: {percent}%
        </span>
        <span className="tracker-metrics">
          {completedSteps}/{totalSteps} {t.stepsDone} • {sandboxPassed} {t.sandboxDone} •{" "}
          {scamChecks} {t.scamDone}
        </span>
      </div>

      <div
        className="progress-track"
        role="progressbar"
        aria-valuenow={percent}
        aria-valuemin={0}
        aria-valuemax={100}
      >
        <div className="progress-fill" style={{ width: `${percent}%` }} />
      </div>

      <div className="feedback-row">
        <span className="feedback-label">
          {feedbackSubmitted
            ? `${t.thanks} (${helpfulCount} ${t.communityCount})`
            : t.helpfulPrompt}
        </span>
        <div className="feedback-actions">
          <button
            type="button"
            className={`feedback-btn ${feedbackSubmitted === "helpful" ? "selected" : ""}`}
            onClick={() => onSubmitFeedback("helpful")}
          >
            <ThumbsUp size={16} />
            {t.helpfulYes}
          </button>
          <button
            type="button"
            className={`feedback-btn ${feedbackSubmitted === "not_helpful" ? "selected" : ""}`}
            onClick={() => onSubmitFeedback("not_helpful")}
          >
            <ThumbsDown size={16} />
            {t.helpfulNo}
          </button>
        </div>
      </div>
    </section>
  );
}
