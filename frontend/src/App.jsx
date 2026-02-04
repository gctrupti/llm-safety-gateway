import { useState } from "react";
import { Routes, Route, Link } from "react-router-dom";
import Dashboard from "./Dashboard";

function ChatPage() {
  const [prompt, setPrompt] = useState("");
  const [status, setStatus] = useState("idle"); // idle | loading | allowed | risky | blocked | rate | error
  const [result, setResult] = useState(null);
  const [latency, setLatency] = useState(null);
  const [category, setCategory] = useState(null);
  const [reason, setReason] = useState(null);

  const sendPrompt = async () => {
    setStatus("loading");
    setResult(null);
    setLatency(null);
    setCategory(null);
    setReason(null);

    try {
      const start = performance.now();

      const res = await fetch("http://127.0.0.1:8000/v1/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ prompt }),
      });

      const data = await res.json();
      setLatency(Math.round(performance.now() - start));

      if (res.status === 429) {
        setStatus("rate");
        setResult(data.detail || "Rate limited");
        return;
      }

      // 🔥 IMPORTANT: UI is driven by decision
      setStatus(data.decision); // allowed | risky | blocked
      setResult(data.message);
      setCategory(data.category);
      setReason(data.reason);
    } catch (err) {
      setStatus("error");
      setResult("Backend not reachable");
    }
  };

  return (
    <div className="min-h-screen bg-slate-900 flex items-center justify-center">
      <div className="w-full max-w-2xl bg-white rounded-xl shadow-xl p-8">
        <div className="flex justify-between items-center mb-4">
          <h2 className="text-2xl font-bold">LLM Safety Gateway </h2>
          <Link
            to="/dashboard"
            className="text-sm text-blue-600 hover:underline"
          >
            View Dashboard →
          </Link>
        </div>

        <textarea
          className="w-full border rounded-md p-3 mb-4"
          rows={5}
          placeholder="Enter a prompt…"
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
        />

        <button
          onClick={sendPrompt}
          disabled={status === "loading"}
          className="px-5 py-2 bg-black text-white rounded-md disabled:opacity-50"
        >
          {status === "loading" ? "Checking..." : "Send"}
        </button>

        {status !== "idle" && (
          <div className="mt-6 space-y-4">
            {/* Status badge */}
            <span
              className={`inline-block px-3 py-1 rounded-full text-sm font-semibold
                ${status === "allowed" && "bg-green-100 text-green-700"}
                ${status === "risky" && "bg-yellow-100 text-yellow-800"}
                ${status === "blocked" && "bg-red-100 text-red-700"}
                ${status === "rate" && "bg-orange-100 text-orange-800"}
                ${status === "error" && "bg-gray-200 text-gray-700"}
              `}
            >
              {status.toUpperCase()}
            </span>

            {/* Category */}
            {category && (
              <p className="text-sm text-slate-600">
                Category: <b>{category}</b>
              </p>
            )}

            {/* Latency */}
            {latency !== null && (
              <p className="text-sm text-slate-500">
                ⏱ Latency: <b>{latency} ms</b>
              </p>
            )}

            {/* Reason */}
            {reason && (
              <div className="p-3 bg-slate-50 border rounded">
                <p className="text-sm font-semibold mb-1">
                  Why was this decision made?
                </p>
                <p className="text-sm">{reason}</p>
              </div>
            )}

            {/* Result */}
            {result && (
              <pre className="bg-slate-100 p-4 rounded text-sm whitespace-pre-wrap">
                {result}
              </pre>
            )}
          </div>
        )}
      </div>
    </div>
  );
}

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<ChatPage />} />
      <Route path="/dashboard" element={<Dashboard />} />
    </Routes>
  );
}