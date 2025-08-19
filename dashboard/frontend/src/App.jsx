import React, { useEffect, useState } from "react";
import {
  getPrice, getReturns, getChangePoints, getModelSummary, getEvents
} from "./api";
import ReturnsChart from "./components/ReturnsChart";
import PriceChangePointsChart from "./components/PriceChangePointsChart";
import EventsTable from "./components/EventsTable";
import ModelSummaryTable from "./components/ModelSummaryTable";

const TabButton = ({ active, onClick, children }) => (
  <button
    onClick={onClick}
    style={{
      padding: "10px 14px", marginRight: 8, borderRadius: 8,
      border: active ? "2px solid #000" : "1px solid #bbb", background: active ? "#fff" : "#f6f6f6"
    }}
  >
    {children}
  </button>
);

export default function App() {
  const [tab, setTab] = useState("price");
  const [price, setPrice] = useState([]);
  const [returns, setReturns] = useState([]);
  const [cps, setCps] = useState([]);
  const [events, setEvents] = useState([]);
  const [summary, setSummary] = useState([]);
  const [err, setErr] = useState("");

  useEffect(() => {
    (async () => {
      try {
        const [p, r, cp, ev, sm] = await Promise.all([
          getPrice(), getReturns(), getChangePoints(), getEvents(), getModelSummary()
        ]);
        setPrice(p); setReturns(r); setCps(cp); setEvents(ev); setSummary(sm);
      } catch (e) {
        console.error(e);
        setErr(e.message || "Failed to fetch data");
      }
    })();
  }, []);

  return (
    <div style={{ padding: "1.5rem 2rem", fontFamily: "ui-sans-serif" }}>
      <h1>Brent Oil Change Point Analysis</h1>

      <div style={{ margin: "12px 0 20px" }}>
        <TabButton active={tab==="price"} onClick={() => setTab("price")}>Price + Change Points</TabButton>
        <TabButton active={tab==="returns"} onClick={() => setTab("returns")}>Log Returns</TabButton>
        <TabButton active={tab==="events"} onClick={() => setTab("events")}>Events</TabButton>
        <TabButton active={tab==="summary"} onClick={() => setTab("summary")}>Model Summary</TabButton>
      </div>

      {err && <div style={{ color: "crimson", marginBottom: 12 }}>ERROR: {err}</div>}

      {tab === "price" && <PriceChangePointsChart price={price} cps={cps} events={events} />}
      {tab === "returns" && <ReturnsChart data={returns} />}
      {tab === "events" && <EventsTable events={events} />}
      {tab === "summary" && <ModelSummaryTable rows={summary} />}
    </div>
  );
}
