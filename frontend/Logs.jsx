import { useEffect, useState } from "react";

export default function Logs() {
  const [logs, setLogs] = useState([]);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/v1/logs")
      .then(res => res.json())
      .then(setLogs);
  }, []);

  return (
    <div className="mt-8">
      <h3 className="font-bold mb-2">Recent Requests</h3>
      <div className="space-y-2 max-h-60 overflow-auto">
        {logs.map((l, i) => (
          <div key={i} className="text-sm p-2 bg-slate-100 rounded">
            <span>{l.ip}</span> • {l.allowed ? "🟢" : "🔴"} • {l.latency}ms  
            <div className="text-gray-500 truncate">{l.prompt}</div>
          </div>
        ))}
      </div>
    </div>
  );
}