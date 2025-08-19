import React from "react";

export default function ModelSummaryTable({ rows }) {
  // Protect against undefined/null
  if (!rows || !rows.length) {
    return <div>No model summary yet.</div>;
  }

  const cols = Object.keys(rows[0] || {});
  return (
    <div style={{ overflowX: "auto" }}>
      <table width="100%" cellPadding="8">
        <thead>
          <tr>
            {cols.map(c => (
              <th key={c} align="left">{c}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {rows.map((r, i) => (
            <tr key={i}>
              {cols.map(c => (
                <td key={c}>{String(r[c])}</td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
