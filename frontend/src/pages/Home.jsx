import Navbar from "../components/Navbar";
import MessageInput from "../components/MessageInput";

export default function Home() {
  return (
    <div className="min-h-screen bg-[#020817] text-white">

      <Navbar />

      <section
        id="home"
        className="max-w-6xl mx-auto px-4 sm:px-6 pt-16 pb-12"
      >

        <div className="text-center max-w-3xl mx-auto">

          <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-blue-500/10 border border-blue-500/20 text-blue-400 text-sm mb-6">
            🌍 AI-Powered Cross-Cultural Communication
          </div>

          <h1 className="text-5xl md:text-6xl font-bold tracking-tight">
            CultureBridge{" "}
            <span className="text-blue-500">
              AI
            </span>
          </h1>

          <p className="text-slate-400 text-lg md:text-xl mt-5 leading-8">
            Communicate beyond borders with AI-powered
            cultural adaptation.
          </p>

          <p className="text-slate-500 max-w-2xl mx-auto mt-3">
            Analyze your message, understand cultural differences,
            and create communication that fits your target culture.
          </p>

        </div>

      </section>

      <main className="max-w-6xl mx-auto px-4 sm:px-6 pb-20">

        <div className="rounded-3xl border border-slate-800 bg-slate-950/60 backdrop-blur-xl shadow-2xl p-5 sm:p-8">

          <MessageInput />

        </div>

      </main>

      <footer className="border-t border-slate-800">

        <div className="max-w-6xl mx-auto px-4 sm:px-6 py-8">

          <div className="flex flex-col md:flex-row items-center justify-between gap-4">

            <div>
              <p className="text-white font-semibold">
                🌍 CultureBridge AI
              </p>

              <p className="text-slate-500 text-sm mt-1">
                Communicate Beyond Borders
              </p>
            </div>

            <p className="text-slate-600 text-sm">
              NLP • AI • Cross-Cultural Communication
            </p>

          </div>

        </div>

      </footer>

    </div>
  );
}