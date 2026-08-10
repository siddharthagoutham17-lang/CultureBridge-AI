export default function ScoreCards({ scores }) {
  if (!scores) {
    return null;
  }

  const items = [
    {
      label: "Politeness",
      value: scores.politeness ?? 0,
    },
    {
      label: "Professionalism",
      value: scores.professionalism ?? 0,
    },
    {
      label: "Cultural Match",
      value: scores.cultural_match ?? 0,
    },
    {
      label: "Formality",
      value: scores.formality ?? 0,
    },
  ];

  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">

      {items.map((item) => {
        const value = Math.min(
          Math.max(Number(item.value) || 0, 0),
          100
        );

        return (
          <div
            key={item.label}
            className="rounded-2xl bg-slate-900 border border-slate-700 p-5 text-center"
          >

            {/* Circular score */}

            <div className="relative w-20 h-20 mx-auto mb-4">

              <svg
                className="w-20 h-20 -rotate-90"
                viewBox="0 0 100 100"
              >
                <circle
                  cx="50"
                  cy="50"
                  r="42"
                  fill="none"
                  stroke="currentColor"
                  strokeWidth="8"
                  className="text-slate-800"
                />

                <circle
                  cx="50"
                  cy="50"
                  r="42"
                  fill="none"
                  stroke="currentColor"
                  strokeWidth="8"
                  strokeLinecap="round"
                  strokeDasharray="263.9"
                  strokeDashoffset={
                    263.9 - (263.9 * value) / 100
                  }
                  className="text-blue-500 transition-all duration-700"
                />
              </svg>

              <div className="absolute inset-0 flex items-center justify-center">
                <span className="text-white font-bold text-lg">
                  {value}%
                </span>
              </div>

            </div>

            <p className="text-slate-300 text-sm font-semibold">
              {item.label}
            </p>

          </div>
        );
      })}

    </div>
  );
}