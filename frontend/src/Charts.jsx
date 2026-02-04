import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  LineChart,
  Line,
  CartesianGrid,
} from "recharts";

export default function Charts({ summary, logs }) {
  if (!summary || !logs) return null;

  const barData = [
    { name: "Allowed", value: summary.allowed },
    { name: "Blocked", value: summary.blocked },
    { name: "Risky", value: summary.risky },
    { name: "Rate", value: summary.rate_limited },
  ];

  const timeData = logs
    .slice()
    .reverse()
    .map((l, i) => ({
      index: i + 1,
      latency: l.latency,
    }));

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mt-10">
      <div className="bg-white p-4 rounded shadow">
        <h3 className="font-semibold mb-2">Requests by Decision</h3>
        <ResponsiveContainer width="100%" height={250}>
          <BarChart data={barData}>
            <XAxis dataKey="name" />
            <YAxis />
            <Tooltip />
            <Bar dataKey="value" fill="#6366f1" />
          </BarChart>
        </ResponsiveContainer>
      </div>

      <div className="bg-white p-4 rounded shadow">
        <h3 className="font-semibold mb-2">Latency Over Time</h3>
        <ResponsiveContainer width="100%" height={250}>
          <LineChart data={timeData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="index" />
            <YAxis />
            <Tooltip />
            <Line type="monotone" dataKey="latency" stroke="#22c55e" />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}