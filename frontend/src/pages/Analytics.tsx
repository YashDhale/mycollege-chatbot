import { useEffect, useState } from "react";
import { getAnalyticsSummary } from "../api/backend";

export default function Analytics() {
  const [summary, setSummary] = useState<any>(null);

  useEffect(() => {
    getAnalyticsSummary().then(setSummary);
  }, []);

  return (
    <div className="p-6">
      <h2 className="text-xl font-semibold mb-4">📈 Analytics Dashboard</h2>
      {summary ? (
        <>
          <p className="text-gray-400 mb-4">Total logs: {summary.total_logs}</p>
          <img
            src="http://localhost:8000/analytics/charts/queries-per-hour"
            alt="chart"
            className="rounded-lg border border-gray-700"
          />
          <table className="mt-6 w-full text-sm border border-gray-700">
            <thead className="bg-gray-800">
              <tr>
                <th className="p-2 text-left">Query</th>
                <th className="p-2 text-left">Response</th>
              </tr>
            </thead>
            <tbody>
              {summary.latest.map((r: any, i: number) => (
                <tr key={i} className="border-b border-gray-700">
                  <td className="p-2">{r.query}</td>
                  <td className="p-2 text-gray-400">{r.response.slice(0, 80)}...</td>
                </tr>
              ))}
            </tbody>
          </table>
        </>
      ) : (
        <p>Loading...</p>
      )}
    </div>
  );
}
