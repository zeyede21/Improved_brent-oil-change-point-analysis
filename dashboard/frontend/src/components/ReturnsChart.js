import React from "react";
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip } from "recharts";

export default function ReturnsChart({ data }) {
  return (
    <div>
      <h2 className="text-xl font-semibold">Log Returns</h2>
      <LineChart width={800} height={400} data={data}>
        <CartesianGrid stroke="#ccc" />
        <XAxis dataKey="date" hide />
        <YAxis />
        <Tooltip />
        <Line type="monotone" dataKey="log_return" stroke="#8884d8" />
      </LineChart>
    </div>
  );
}
