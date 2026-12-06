import { useEffect, useState } from "react";
import {
  AlertTriangle,
  ArrowLeft,
  CheckCircle2,
  FileText,
  Lock,
  ShieldCheck,
  Smartphone,
  Store,
  XCircle,
} from "lucide-react";
import { api } from "../services/api";

const DUMMY_NAMES = {
  "ramesh-kirana@upi": "Ramesh Kirana Store",
  "shopkeeper@okaxis": "Raju Kirana & General Store",
  "ramu.dairy@oksbi": "Ramu Village Dairy Booth",
  "csc.seva@okicici": "Gram Panchayat Digital Seva",
};

export default function PracticeTab({ language, sessionId, t, onSummaryUpdate }) {
  // Realistic UPI Smartphone App Simulator state
  const [appMode, setAppMode] = useState("pay"); // 'pay' | 'trap'
  const [payStage, setPayStage] = useState("details"); // 'details' | 'pin' | 'receipt'
  const [upiId, setUpiId] = useState("ramesh-kirana@upi");
  const [verifiedName, setVerifiedName] = useState("Ramesh Kirana Store");
  const [amount, setAmount] = useState("50");
  const [demoPin, setDemoPin] = useState("1234");
  const [upiResult, setUpiResult] = useState(null);
  const [trapResult, setTrapResult] = useState(null);

  // Mock Welfare Form state (pre-filled dummy citizen data)
  const [fullName, setFullName] = useState("Ramesh Kumar");
  const [village, setVillage] = useState("Narsapur Mandal");
  const [rationId, setRationId] = useState("DEMO-RC1042");
  const [ifsc, setIfsc] = useState("SBIN0001234");
  const [scheme, setScheme] = useState(t.schemeOptions[0]);
  const [welfareErrors, setWelfareErrors] = useState({});
  const [welfareResult, setWelfareResult] = useState(null);

  useEffect(() => {
    setScheme(t.schemeOptions[0]);
  }, [language, t.schemeOptions]);

  const handleVerifyName = () => {
    const clean = upiId.trim().toLowerCase();
    setVerifiedName(DUMMY_NAMES[clean] || "Verified Practice Merchant (Demo)");
  };

  const handleProceedToPin = (e) => {
    e.preventDefault();
    setUpiResult(null);
    handleVerifyName();
    setPayStage("pin");
  };

  const handleConfirmPinPay = async (e) => {
    e.preventDefault();
    try {
      const res = await api.checkUpiSandbox({
        session_id: sessionId,
        language,
        mode: "pay",
        upi_id: upiId,
        amount: Number(amount),
        pin: demoPin,
      });
      setUpiResult(res);
      setPayStage("receipt");
      if (res.summary && onSummaryUpdate) onSummaryUpdate(res.summary);
    } catch (err) {
      setUpiResult({
        passed: false,
        message: err.payload?.message || err.message,
      });
    }
  };

  const handleResetPay = () => {
    setPayStage("details");
    setUpiResult(null);
  };

  const handleTrapChoice = async (choice) => {
    try {
      const res = await api.checkUpiSandbox({
        session_id: sessionId,
        language,
        mode: "cashback_trap",
        choice,
      });
      setTrapResult(res);
      if (res.summary && onSummaryUpdate) onSummaryUpdate(res.summary);
    } catch (err) {
      setTrapResult({ passed: false, message: err.message });
    }
  };

  const handleWelfareSubmit = async (e) => {
    e.preventDefault();
    setWelfareErrors({});
    try {
      const res = await api.submitWelfareSandbox({
        session_id: sessionId,
        language,
        full_name: fullName,
        village,
        ration_id: rationId,
        ifsc,
        scheme,
      });
      setWelfareResult(res);
      if (res.summary && onSummaryUpdate) onSummaryUpdate(res.summary);
    } catch (err) {
      setWelfareErrors(err.payload?.errors || {});
      setWelfareResult({
        passed: false,
        message: err.payload?.message || err.message,
      });
    }
  };

  return (
    <div style={{ display: "flex", flexDirection: "column", gap: "14px" }}>
      <div className="sandbox-banner" role="status">
        <ShieldCheck size={26} style={{ flexShrink: 0 }} />
        <span>{t.banner}</span>
      </div>

      {/* 1. Realistic Smartphone UPI App Simulator */}
      <section className="card">
        <h2 className="section-title">
          <Smartphone size={22} color="#5b21b6" />
          {t.upiTitle}
        </h2>
        <p className="section-desc">{t.subtitle}</p>

        <div className="upi-phone-shell">
          <div className="upi-app-bar">
            <div>
              <p className="upi-app-title">{t.upiAppBrand}</p>
              <p className="upi-app-sub">{t.upiAppSub}</p>
            </div>
            <span className="ai-pill" style={{ background: "#4c1d95", color: "#f3e8ff", borderColor: "#7c3aed" }}>
              DEMO
            </span>
          </div>

          <div className="upi-mode-tabs" role="tablist">
            <button
              type="button"
              role="tab"
              aria-selected={appMode === "pay"}
              className={`upi-mode-btn ${appMode === "pay" ? "active" : ""}`}
              onClick={() => {
                setAppMode("pay");
                setUpiResult(null);
              }}
            >
              {t.modePayTab}
            </button>
            <button
              type="button"
              role="tab"
              aria-selected={appMode === "trap"}
              className={`upi-mode-btn ${appMode === "trap" ? "active" : ""}`}
              onClick={() => {
                setAppMode("trap");
                setTrapResult(null);
              }}
            >
              {t.modeTrapTab}
            </button>
          </div>

          <div className="upi-screen-body">
            {appMode === "pay" && payStage === "details" && (
              <form onSubmit={handleProceedToPin}>
                <p className="field-hint" style={{ marginTop: 0 }}>
                  {t.merchantHint}
                </p>

                <div className="upi-merchant-card" style={{ marginBottom: 12 }}>
                  <div className="upi-avatar">
                    <Store size={20} />
                  </div>
                  <div style={{ flex: 1 }}>
                    <div style={{ fontWeight: 800, fontSize: "0.96rem" }}>
                      {verifiedName || DUMMY_NAMES[upiId.trim().toLowerCase()] || "Demo Merchant"}
                    </div>
                    <div style={{ fontSize: "0.82rem", color: "#475569" }}>
                      {upiId}
                    </div>
                  </div>
                </div>

                <div className="field-group">
                  <label className="field-label" htmlFor="upi-id-input">
                    {t.upiIdLabel}
                  </label>
                  <div style={{ display: "flex", gap: 8 }}>
                    <input
                      id="upi-id-input"
                      type="text"
                      className="text-input"
                      value={upiId}
                      onChange={(e) => {
                        setUpiId(e.target.value);
                        setVerifiedName("");
                      }}
                    />
                    <button
                      type="button"
                      className="secondary-btn"
                      onClick={handleVerifyName}
                      style={{ whiteSpace: "nowrap" }}
                    >
                      {t.upiVerifyBtn}
                    </button>
                  </div>
                  {verifiedName && (
                    <span className="field-hint" style={{ color: "#15803d", fontWeight: 700 }}>
                      {t.upiVerifiedLabel} {verifiedName}
                    </span>
                  )}
                </div>

                <div className="field-group">
                  <label className="field-label" htmlFor="upi-amount-input">
                    {t.upiAmountLabel}
                  </label>
                  <input
                    id="upi-amount-input"
                    type="number"
                    min="1"
                    max="10000"
                    className="text-input"
                    value={amount}
                    onChange={(e) => setAmount(e.target.value)}
                  />
                </div>

                <button type="submit" className="primary-btn" style={{ background: "#5b21b6" }}>
                  {t.upiNextPinBtn}
                </button>
              </form>
            )}

            {appMode === "pay" && payStage === "pin" && (
              <form onSubmit={handleConfirmPinPay}>
                <div className="upi-pin-screen">
                  <Lock size={24} color="#c4b5fd" style={{ marginBottom: 6 }} />
                  <div style={{ fontWeight: 800, fontSize: "1.02rem" }}>
                    {t.upiPinTitle}
                  </div>
                  <div style={{ fontSize: "0.86rem", color: "#cbd5e1", marginTop: 4 }}>
                    {verifiedName || upiId} • ₹{amount}
                  </div>

                  <input
                    type="password"
                    inputMode="numeric"
                    maxLength={6}
                    className="upi-pin-input"
                    value={demoPin}
                    onChange={(e) => setDemoPin(e.target.value.replace(/\D/g, ""))}
                    aria-label={t.upiPinTitle}
                  />
                  <div style={{ fontSize: "0.78rem", color: "#fde047" }}>
                    {t.upiPinHint}
                  </div>
                </div>

                {upiResult && !upiResult.passed && (
                  <div className="result-banner fail">{upiResult.message}</div>
                )}

                <div style={{ display: "grid", gridTemplateColumns: "auto 1fr", gap: 8, marginTop: 12 }}>
                  <button
                    type="button"
                    className="secondary-btn"
                    onClick={() => {
                      setPayStage("details");
                      setUpiResult(null);
                    }}
                  >
                    <ArrowLeft size={18} />
                    {t.upiBackBtn}
                  </button>
                  <button type="submit" className="primary-btn" style={{ background: "#15803d" }}>
                    {t.upiConfirmPayBtn}
                  </button>
                </div>
              </form>
            )}

            {appMode === "pay" && payStage === "receipt" && upiResult && (
              <div>
                <div className="upi-receipt">
                  <CheckCircle2 size={38} style={{ marginBottom: 6 }} />
                  <div style={{ fontWeight: 900, fontSize: "1.1rem" }}>
                    {t.upiReceiptTitle}
                  </div>
                  <div style={{ fontSize: "1.8rem", fontWeight: 900, margin: "6px 0" }}>
                    ₹{upiResult.amount}
                  </div>
                  <div style={{ fontSize: "0.9rem" }}>
                    {t.upiPaidTo}: <strong>{upiResult.recipient_name}</strong>
                  </div>
                  <div style={{ fontSize: "0.8rem", opacity: 0.9, marginTop: 4 }}>
                    {t.upiTxnId}: {upiResult.txn_id}
                  </div>
                </div>

                <div className="result-banner pass">{upiResult.message}</div>

                <button
                  type="button"
                  className="secondary-btn"
                  style={{ width: "100%", marginTop: 10 }}
                  onClick={handleResetPay}
                >
                  {t.upiTryAnother}
                </button>
              </div>
            )}

            {appMode === "trap" && (
              <div className="upi-trap-card">
                <span className="upi-trap-header">
                  <AlertTriangle size={14} style={{ verticalAlign: "text-bottom", marginRight: 4 }} />
                  {t.trapBanner}
                </span>
                <div style={{ fontWeight: 800, fontSize: "0.98rem" }}>{t.trapFrom}</div>
                <div style={{ fontSize: "1.6rem", fontWeight: 900, color: "#b91c1c", margin: "4px 0" }}>
                  {t.trapAmount}
                </div>
                <p style={{ margin: "0 0 12px", fontSize: "0.92rem", color: "#334155" }}>
                  {t.trapMessage}
                </p>

                <div style={{ display: "flex", flexDirection: "column", gap: 10 }}>
                  <button
                    type="button"
                    className="safe-btn"
                    onClick={() => handleTrapChoice("reject")}
                  >
                    <CheckCircle2 size={20} />
                    {t.trapRejectBtn}
                  </button>
                  <button
                    type="button"
                    className="danger-btn"
                    onClick={() => handleTrapChoice("enter_pin")}
                  >
                    <XCircle size={20} />
                    {t.trapAcceptPinBtn}
                  </button>
                </div>

                {trapResult && (
                  <div className={`result-banner ${trapResult.passed ? "pass" : "fail"}`}>
                    <div>{trapResult.message}</div>
                    <button
                      type="button"
                      className="secondary-btn"
                      style={{ marginTop: 8, minHeight: 40, width: "100%" }}
                      onClick={() => setTrapResult(null)}
                    >
                      {t.trapResetBtn}
                    </button>
                  </div>
                )}
              </div>
            )}
          </div>
        </div>
      </section>

      {/* 2. Mock Welfare Form Sandbox */}
      <section className="card">
        <h3 className="section-title" style={{ fontSize: "1.08rem" }}>
          <FileText size={22} color="#1d4ed8" />
          {t.welfareTitle}
        </h3>
        <p className="section-desc">{t.welfareDesc}</p>

        <form onSubmit={handleWelfareSubmit}>
          <div className="field-group">
            <label className="field-label" htmlFor="welfare-name">
              {t.fullNameLabel}
            </label>
            <input
              id="welfare-name"
              type="text"
              className="text-input"
              value={fullName}
              onChange={(e) => setFullName(e.target.value)}
            />
            {welfareErrors.full_name && (
              <span className="field-error">{welfareErrors.full_name}</span>
            )}
          </div>

          <div className="field-group">
            <label className="field-label" htmlFor="welfare-village">
              {t.villageLabel}
            </label>
            <input
              id="welfare-village"
              type="text"
              className="text-input"
              value={village}
              onChange={(e) => setVillage(e.target.value)}
            />
            {welfareErrors.village && (
              <span className="field-error">{welfareErrors.village}</span>
            )}
          </div>

          <div className="field-group">
            <label className="field-label" htmlFor="welfare-ration">
              {t.rationIdLabel}
            </label>
            <input
              id="welfare-ration"
              type="text"
              className="text-input"
              value={rationId}
              onChange={(e) => setRationId(e.target.value)}
            />
            {welfareErrors.ration_id && (
              <span className="field-error">{welfareErrors.ration_id}</span>
            )}
          </div>

          <div className="field-group">
            <label className="field-label" htmlFor="welfare-ifsc">
              {t.ifscLabel}
            </label>
            <input
              id="welfare-ifsc"
              type="text"
              className="text-input"
              value={ifsc}
              onChange={(e) => setIfsc(e.target.value)}
            />
            {welfareErrors.ifsc && (
              <span className="field-error">{welfareErrors.ifsc}</span>
            )}
          </div>

          <div className="field-group">
            <label className="field-label" htmlFor="welfare-scheme">
              {t.schemeLabel}
            </label>
            <select
              id="welfare-scheme"
              className="text-input"
              value={scheme}
              onChange={(e) => setScheme(e.target.value)}
            >
              {t.schemeOptions.map((opt) => (
                <option key={opt} value={opt}>
                  {opt}
                </option>
              ))}
            </select>
          </div>

          <button type="submit" className="primary-btn">
            {t.submitWelfareBtn}
          </button>
        </form>

        {welfareResult && (
          <div className={`result-banner ${welfareResult.passed ? "pass" : "fail"}`}>
            <div>{welfareResult.message}</div>
            {welfareResult.reference_id && (
              <div style={{ marginTop: 6 }}>
                Ref ID: <strong>{welfareResult.reference_id}</strong>
              </div>
            )}
          </div>
        )}
      </section>
    </div>
  );
}
