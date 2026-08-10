export default function RiskCard({ risk }) {
  if (!risk) {
    return null;
  }

  const level = risk.risk_level || "UNKNOWN";
  const score = Math.min(
    Math.max(Number(risk.risk_score) || 0, 0),
    100
  );

  const isHigh = level === "HIGH";
  const isMedium = level === "MEDIUM";

  const badgeClass = isHigh
    ? "bg-red-500/20 text-red-400"
    : isMedium
    ? "bg-yellow-500/20 text-yellow-400"
    : "bg-green-500/20 text-green-400";

  const barClass = isHigh
    ? "bg-red-500"
    : isMedium
    ? "bg-yellow-500"
    : "bg-green-500";

  return (
    <div className="rounded-2xl bg-slate-950 border border-slate-700 p-6 mb-6">

      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-5">

        <div>
          <p className="text-slate-400 text-sm uppercase tracking-wider">
            Cultural Risk Analysis
          </p>

          <p className="text-slate-500 text-sm mt-1">
            Potential for cultural misunderstanding
          </p>
        </div>

        <span
          className={`px-4 py-2 rounded-full text-sm font-bold w-fit ${badgeClass}`}
        >
          {level}
        </span>

      </div>

      <div className="flex items-end gap-2">

        <span className="text-5xl font-bold text-white">
          {score}
        </span>

        <span className="text-slate-500 text-lg mb-1">
          / 100
        </span>

      </div>

      <div className="mt-5 h-2 rounded-full bg-slate-800 overflow-hidden">

        <div
          className={`h-full rounded-full transition-all duration-700 ${barClass}`}
          style={{ width: `${score}%` }}
        />

      </div>

      <p className="text-slate-400 mt-4 leading-6">
        {risk.reason || "No risk explanation available."}
      </p>

    </div>
  );
}