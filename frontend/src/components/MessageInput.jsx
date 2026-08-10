import { useState } from "react";
import { adaptMessage } from "../services/api";
import Dropdowns from "./Dropdowns";
import GenerateButton from "./GenerateButton";
import ScoreCards from "./ScoreCards";
import RiskCard from "./RiskCard";
import ResultCard from "./ResultCard";
import ExplanationCard from "./ExplanationCard";
import CountryProfile from "./CountryProfile";

export default function MessageInput() {
  const [text, setText] = useState("");
  const [country, setCountry] = useState("Japan");
  const [relationship, setRelationship] = useState("Boss");
  const [communicationType, setCommunicationType] =
    useState("Business Email");
  const [formality, setFormality] = useState("Formal");

  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [copied, setCopied] = useState(false);

  const handleGenerate = async () => {
    if (!text.trim()) {
      setError("Please enter a message.");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);
    setCopied(false);

    try {
      const data = await adaptMessage({
        text,
        country,
        relationship,
        communication_type: communicationType,
        formality,
      });

      console.log("FULL API RESPONSE:", data);
      setResult(data);
    } catch (err) {
      console.error("API Error:", err);

      setError(
        "Unable to connect to the backend. Make sure FastAPI is running."
      );
    } finally {
      setLoading(false);
    }
  };

  const handleCopy = async () => {
    const message = result?.after?.message;

    if (!message) return;

    try {
      await navigator.clipboard.writeText(message);

      setCopied(true);

      setTimeout(() => {
        setCopied(false);
      }, 2000);
    } catch (err) {
      console.error("Copy failed:", err);
    }
  };

  const handleClear = () => {
    setText("");
    setResult(null);
    setError("");
    setCopied(false);
  };

  return (
    <div className="space-y-6">

      {/* MESSAGE INPUT */}

      <div>
        <div className="flex justify-between items-center mb-3">

          <label className="text-white text-lg font-semibold">
            Enter your message
          </label>

          <button
            type="button"
            onClick={handleClear}
            className="text-slate-400 hover:text-white text-sm transition"
          >
            Clear
          </button>

        </div>

        <textarea
          rows="6"
          maxLength="2000"
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder="Example: Can we discuss this tomorrow?"
          className="w-full rounded-xl bg-slate-900 border border-slate-700 text-white p-4 outline-none focus:border-blue-500 resize-none transition"
        />

        <div className="flex justify-end mt-1">
          <span className="text-slate-500 text-sm">
            {text.length} / 2000
          </span>
        </div>
      </div>

      {/* CONTEXT PARAMETERS */}

      <Dropdowns
        country={country}
        setCountry={setCountry}
        relationship={relationship}
        setRelationship={setRelationship}
        communicationType={communicationType}
        setCommunicationType={setCommunicationType}
        formality={formality}
        setFormality={setFormality}
      />

      {/* GENERATE BUTTON */}

      <GenerateButton
        onClick={handleGenerate}
        loading={loading}
      />

      {/* ERROR */}

      {error && (
        <div className="rounded-xl border border-red-500/40 bg-red-500/10 text-red-300 p-4">
          {error}
        </div>
      )}

      {/* RESULTS */}

      {result && (
        <div className="mt-10 space-y-6">

          {/* RESULT HEADER */}

          <div className="rounded-2xl bg-slate-900 border border-slate-700 p-4 sm:p-6">

            <div className="flex items-center gap-3 mb-6">

              <span className="text-2xl">
                🌍
              </span>

              <div>

                <h2 className="text-2xl font-bold text-white">
                  Cultural Analysis Result
                </h2>

                <p className="text-slate-500 text-sm mt-1">
                  AI-powered cross-cultural communication analysis
                </p>

              </div>

            </div>

            {/* RISK */}

            <RiskCard risk={result.risk} />

            {/* BEFORE / AFTER */}

            <ResultCard
              before={result.before}
              after={result.after}
              onCopy={handleCopy}
              copied={copied}
            />

          </div>

          {/* SCORES */}

          <ScoreCards scores={result.scores} />

        {/* EXPLANATION */}

<ExplanationCard
  explanation={result.explanation}
/>
          {/* COUNTRY PROFILE */}

          <CountryProfile
  country={result.country || country}
  profile={result.country_profile}
/>

        </div>
      )}

    </div>
  );
}