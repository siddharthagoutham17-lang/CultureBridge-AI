export default function Dropdowns({
  country,
  setCountry,
  relationship,
  setRelationship,
  communicationType,
  setCommunicationType,
  formality,
  setFormality,
}) {
  return (
    <div className="rounded-2xl bg-slate-900 border border-slate-700 p-6">

      <h2 className="text-white font-semibold text-lg mb-5">
        Context Parameters
      </h2>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-5">

        {/* TARGET CULTURE */}
        <div>
          <label className="block text-slate-300 mb-2 text-sm">
            Target Culture
          </label>

          <select
            value={country}
            onChange={(e) => setCountry(e.target.value)}
            className="w-full bg-slate-950 border border-slate-700 text-white rounded-xl p-3 outline-none focus:border-blue-500"
          >
            <option>Japan</option>
            <option>India</option>
            <option>United States</option>
            <option>United Kingdom</option>
            <option>Germany</option>
            <option>France</option>
            <option>China</option>
            <option>South Korea</option>
          </select>
        </div>

        {/* RELATIONSHIP */}
        <div>
          <label className="block text-slate-300 mb-2 text-sm">
            Relationship
          </label>

          <select
            value={relationship}
            onChange={(e) => setRelationship(e.target.value)}
            className="w-full bg-slate-950 border border-slate-700 text-white rounded-xl p-3 outline-none focus:border-blue-500"
          >
            <option>Boss</option>
            <option>Client</option>
            <option>Colleague</option>
            <option>Friend</option>
            <option>Teacher</option>
            <option>Employee</option>
          </select>
        </div>

        {/* COMMUNICATION TYPE */}
        <div>
          <label className="block text-slate-300 mb-2 text-sm">
            Communication Type
          </label>

          <select
            value={communicationType}
            onChange={(e) => setCommunicationType(e.target.value)}
            className="w-full bg-slate-950 border border-slate-700 text-white rounded-xl p-3 outline-none focus:border-blue-500"
          >
            <option>Business Email</option>
            <option>Email</option>
            <option>Chat</option>
            <option>Meeting</option>
            <option>Message</option>
          </select>
        </div>

        {/* FORMALITY */}
        <div>
          <label className="block text-slate-300 mb-2 text-sm">
            Formality
          </label>

          <select
            value={formality}
            onChange={(e) => setFormality(e.target.value)}
            className="w-full bg-slate-950 border border-slate-700 text-white rounded-xl p-3 outline-none focus:border-blue-500"
          >
            <option>Formal</option>
            <option>Standard</option>
            <option>Casual</option>
            <option>Highly Formal</option>
          </select>
        </div>

      </div>
    </div>
  );
}