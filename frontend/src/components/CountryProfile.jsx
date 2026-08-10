export default function CountryProfile({ country, profile }) {
  if (!profile) {
    return null;
  }

  return (
    <div className="rounded-2xl bg-slate-900 border border-slate-700 p-6">

      <div className="flex items-center gap-3 mb-5">
        <div className="w-10 h-10 rounded-xl bg-blue-500/10 flex items-center justify-center text-xl">
          🌏
        </div>

        <div>
          <h2 className="text-xl font-bold text-white">
            {country || "Country"} Profile
          </h2>

          <p className="text-slate-500 text-sm mt-1">
            Cultural communication characteristics
          </p>
        </div>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">

        {Object.entries(profile).map(([key, value]) => (
          <div
            key={key}
            className="rounded-xl bg-slate-950 border border-slate-700 p-4"
          >

            <p className="text-slate-400 text-sm capitalize">
              {key.replaceAll("_", " ")}
            </p>

            <p className="text-white font-medium mt-2 leading-6">
              {String(value)}
            </p>

          </div>
        ))}

      </div>

    </div>
  );
}