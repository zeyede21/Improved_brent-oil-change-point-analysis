import React from "react";
import {
  ResponsiveContainer, LineChart, Line, XAxis, YAxis, Tooltip, CartesianGrid, ReferenceLine
} from "recharts";

export default function PriceChangePointsChart({ price, cps, events = [] }) {
  const cpDates = new Set(cps.map(d => d.date));
  const eventDates = new Set(events.map(d => d.date));

  return (
    <ResponsiveContainer width="100%" height={420}>
      <LineChart data={price}>
        <CartesianGrid strokeDasharray="3 3" />
        <XAxis dataKey="date" tick={{ fontSize: 10 }} />
        <YAxis />
        <Tooltip />
        <Line type="monotone" dataKey="price" dot={false} />
        {price.map((row, i) =>
          cpDates.has(row.date) ? (
            <ReferenceLine key={`cp-${i}`} x={row.date} stroke="red" strokeDasharray="3 3" />
          ) : null
        )}
        {price.map((row, i) =>
          eventDates.has(row.date) ? (
            <ReferenceLine key={`ev-${i}`} x={row.date} stroke="gray" strokeDasharray="1 4" />
          ) : null
        )}
      </LineChart>
    </ResponsiveContainer>
  );
}
