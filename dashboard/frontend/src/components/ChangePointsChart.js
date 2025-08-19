import React from "react";
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ReferenceLine } from "recharts";

export default function ChangePointsChart({ data, cps }) {
  return (
    <div>
      <h2 className="text-xl font-semibold">Detected Change Points</h2>
      <LineChart width={800} height={400} data={data}>
        <CartesianGrid stroke="#ccc" />
        <XAxis dataKey="date" hide />
        <YAxis />
        <Tooltip />
        <Line type="monotone" dataKey="price" stroke="#82ca9d" />
        {cps.map((cp, idx) => (
          <ReferenceLine x={cp.date} stroke="red" label={`CP ${idx+1}`} />
        ))}
      </LineChart>
    </div>
  );
}
