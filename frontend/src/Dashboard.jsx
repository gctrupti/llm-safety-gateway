import { useEffect, useState } from "react";
import Charts from "./Charts";
export default function Dashboard() {
  const [data, setData] = useState(null);

  useEffect(() => {
    fetch("http://localhost:8000/v1/dashboard/logs")
      .then(res => res.json())
      .then(setData);
  }, []);

  if (!data) return <p>Loading...</p>;

  return (
    <div className="p-6">
      <h2 className="text-2xl font-bold mb-4">📊 Request Dashboard</h2>

      <div className="grid grid-cols-4 gap-4 mb-6">
        {Object.entries(data.summary).map(([k, v]) => (
          <div key={k} className="bg-white shadow p-4 rounded">
            <p className="text-gray-500">{k}</p>
            <p className="text-2xl font-bold">{v}</p>
          </div>
        ))}
      </div>
{data.logs.length === 0 && (
  <p className="text-gray-500 text-center py-6">
    No requests yet. Try sending a prompt 👆
  </p>
)}
      <table className="w-full bg-white shadow rounded">
        <thead>
          <tr className="border-b">
            <th className="p-2">Time</th>
            <th className="p-2">IP</th>
            <th className="p-2">Decision</th>
            <th className="p-2">Category</th>
            <th className="p-2">Latency</th>
          </tr>
        </thead>
        <tbody>
          {data.logs.map((l, i) => (
            <tr key={i} className="border-b text-center">
              <td className="p-2">{new Date(l.timestamp).toLocaleTimeString()}</td>
              <td className="p-2">{l.ip}</td>
              <td className="p-2">
  <span
    className={`px-2 py-1 rounded-full text-xs font-semibold
      ${l.decision === "allowed" && "bg-green-100 text-green-700"}
      ${l.decision === "blocked" && "bg-red-100 text-red-700"}
      ${l.decision === "risky" && "bg-yellow-100 text-yellow-800"}
      ${l.decision === "rate_limited" && "bg-orange-100 text-orange-800"}
    `}
  >
    {l.decision}
  </span>
</td>
              <td className="p-2">{l.category}</td>
              <td className="p-2">{l.latency} ms</td>
            </tr>
          ))}
        </tbody>
      </table>
      <Charts summary={data.summary} logs={data.logs} />
    </div>
  );
}