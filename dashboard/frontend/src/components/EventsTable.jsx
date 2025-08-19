import React from "react";

export default function EventsTable({ events }) {
  if (!events?.length) return <div>No events available.</div>;
  return (
    <div style={{ maxHeight: 320, overflow: "auto", border: "1px solid #eee" }}>
      <table width="100%" cellPadding="8">
        <thead>
          <tr><th align="left">Date</th><th align="left">Event</th></tr>
        </thead>
        <tbody>
          {events.map((e, idx) => (
            <tr key={idx}>
              <td>{e.date}</td>
              <td>{e.event || e.label || ""}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
