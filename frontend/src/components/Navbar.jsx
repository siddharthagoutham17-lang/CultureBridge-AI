export default function Navbar() {
  return (
    <nav className="sticky top-0 z-50 border-b border-slate-800 bg-[#020817]/90 backdrop-blur-xl">

      <div className="max-w-6xl mx-auto px-6">

        <div className="h-20 flex items-center justify-between">

          {/* LOGO */}
          <div className="flex items-center gap-3">

            <div className="w-10 h-10 rounded-xl bg-blue-600/20 border border-blue-500/30 flex items-center justify-center text-xl">
              🌍
            </div>

            <div>
              <h1 className="text-white font-bold text-lg">
                CultureBridge AI
              </h1>

              <p className="text-slate-500 text-xs">
                Communicate Beyond Borders
              </p>
            </div>

          </div>


          {/* NAVIGATION */}
          <div className="hidden md:flex items-center gap-8">

            <a
              href="#home"
              className="text-slate-300 hover:text-white text-sm transition"
            >
              Home
            </a>

            <a
              href="#about"
              className="text-slate-400 hover:text-white text-sm transition"
            >
              About
            </a>

            <a
              href="#documentation"
              className="text-slate-400 hover:text-white text-sm transition"
            >
              Documentation
            </a>

          </div>


          {/* RIGHT SIDE */}
          <div className="flex items-center gap-3">

            <button
              type="button"
              className="hidden sm:flex items-center gap-2 px-4 py-2 rounded-lg border border-slate-700 text-slate-300 hover:text-white hover:border-slate-500 transition text-sm"
            >
              GitHub
            </button>

            <button
              type="button"
              className="w-10 h-10 rounded-lg border border-slate-700 flex items-center justify-center text-slate-300 hover:text-white hover:border-slate-500 transition"
              title="Dark mode"
            >
              🌙
            </button>

          </div>

        </div>

      </div>

    </nav>
  );
}