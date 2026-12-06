/**
 * REST client for communicating with the Flask Digital Literacy Assistant API.
 */

const RAW_API_URL = (import.meta.env.VITE_API_URL || "http://localhost:5000").replace(/\/$/, "");
const API_BASE = RAW_API_URL.endsWith("/api") ? RAW_API_URL : `${RAW_API_URL}/api`;

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: {
      "Content-Type": "application/json",
      ...(options.headers || {}),
    },
    ...options,
  });

  const payload = await response.json().catch(() => ({}));
  if (!response.ok) {
    const err = new Error(payload.error || payload.message || "Request failed");
    err.payload = payload;
    err.status = response.status;
    throw err;
  }
  return payload;
}

export const api = {
  getHealth: () => request("/health"),

  getStarters: (lang) => request(`/assistant/starters?lang=${encodeURIComponent(lang)}`),

  askAssistant: (question, language, sessionId) =>
    request("/assistant/ask", {
      method: "POST",
      body: JSON.stringify({ question, language, session_id: sessionId }),
    }),

  getWalkthroughs: (lang, sessionId) =>
    request(
      `/walkthroughs?lang=${encodeURIComponent(lang)}&session_id=${encodeURIComponent(sessionId)}`
    ),

  setStepProgress: (sessionId, walkthroughId, stepNumber, completed) =>
    request("/progress/step", {
      method: "POST",
      body: JSON.stringify({
        session_id: sessionId,
        walkthrough_id: walkthroughId,
        step_number: stepNumber,
        completed,
      }),
    }),

  checkUpiSandbox: (payload) =>
    request("/sandbox/upi-check", {
      method: "POST",
      body: JSON.stringify(payload),
    }),

  submitWelfareSandbox: (payload) =>
    request("/sandbox/welfare-submit", {
      method: "POST",
      body: JSON.stringify(payload),
    }),

  getScamSamples: (lang) => request(`/scam-samples?lang=${encodeURIComponent(lang)}`),

  checkScam: (message, language, sessionId) =>
    request("/scam-check", {
      method: "POST",
      body: JSON.stringify({ message, language, session_id: sessionId }),
    }),

  getProgressSummary: (sessionId) =>
    request(`/progress/summary?session_id=${encodeURIComponent(sessionId)}`),

  submitFeedback: (sessionId, module, rating, language) =>
    request("/feedback", {
      method: "POST",
      body: JSON.stringify({ session_id: sessionId, module, rating, language }),
    }),

  synthesizeSpeech: async (text, language) => {
    const response = await fetch(`${API_BASE}/tts`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text, language }),
    });
    if (!response.ok) {
      const payload = await response.json().catch(() => ({}));
      throw new Error(payload.error || "Speech audio unavailable");
    }
    return response.blob();
  },
};
