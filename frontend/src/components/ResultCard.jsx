export default function ResultCard({
  before,
  after,
  onCopy,
  copied,
}) {
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 gap-5">

      {/* ORIGINAL MESSAGE */}
      <div className="rounded-2xl bg-slate-950 border border-slate-700 p-6">

        <p className="text-slate-400 text-xs font-semibold uppercase tracking-wider mb-3">
          Original Message
        </p>

        <p className="text-white leading-7">
          {before?.message || "No original message available."}
        </p>

      </div>


      {/* CULTURAL ADAPTATION */}
      <div className="rounded-2xl bg-blue-950/40 border border-blue-500/40 p-6">

        <div className="flex items-center justify-between mb-3">

          <p className="text-blue-300 text-xs font-semibold uppercase tracking-wider">
            Cultural Adaptation
          </p>

          <button
            type="button"
            onClick={onCopy}
            className="text-slate-400 hover:text-white text-sm transition"
          >
            {copied ? "✓ Copied" : "📋 Copy"}
          </button>

        </div>

        <p className="text-blue-100 leading-7">
          {after?.message || "No adapted message returned."}
        </p>

      </div>

    </div>
  );
}