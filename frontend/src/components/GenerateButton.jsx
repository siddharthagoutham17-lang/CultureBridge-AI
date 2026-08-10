export default function GenerateButton({
  onClick,
  loading,
}) {
  return (
    <button
      type="button"
      onClick={onClick}
      disabled={loading}
      className="w-full rounded-xl bg-blue-600 hover:bg-blue-700 disabled:bg-blue-900 disabled:cursor-not-allowed text-white font-semibold py-4 transition duration-200"
    >
      {loading ? (
        <span className="flex items-center justify-center gap-2">
          <span className="animate-spin">
            ◌
          </span>

          Analyzing Culture...
        </span>
      ) : (
        "✨ Generate Cultural Analysis"
      )}
    </button>
  );
}