export default function ExplanationCard({ explanation }) {
  if (!explanation || explanation.length === 0) {
    return null;
  }

  const items = Array.isArray(explanation)
    ? explanation
    : [explanation];

  return (
    <div className="rounded-2xl bg-slate-900 border border-slate-700 p-6">

      <div className="mb-5">
        <h2 className="text-xl font-bold text-white">
          💡 Key Cultural Adjustments
        </h2>

        <p className="text-slate-500 text-sm mt-1">
          Why CultureBridge AI changed the original message
        </p>
      </div>

      <div className="space-y-3">

        {items.map((item, index) => (
          <div
            key={index}
            className="flex gap-4 rounded-xl bg-slate-950 border border-slate-700 p-4"
          >

            <div className="flex-shrink-0 w-8 h-8 rounded-full bg-blue-600/20 text-blue-400 flex items-center justify-center font-bold">
              {index + 1}
            </div>

            <div>
              <p className="text-white leading-6">
                {item}
              </p>
            </div>

          </div>
        ))}

      </div>

    </div>
  );
}