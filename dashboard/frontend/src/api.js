const BASE = "http://127.0.0.1:5000";

export async function getPrice() {
  const r = await fetch(`${BASE}/api/price`);
  if (!r.ok) throw new Error("price fetch failed");
  return r.json();
}
export async function getReturns() {
  const r = await fetch(`${BASE}/api/returns`);
  if (!r.ok) throw new Error("returns fetch failed");
  return r.json();
}
export async function getChangePoints() {
  const r = await fetch(`${BASE}/api/change_points`);
  if (!r.ok) throw new Error("change points fetch failed");
  return r.json();
}
export async function getModelSummary() {
  const r = await fetch(`${BASE}/api/model_summary`);
  if (!r.ok) throw new Error("model summary fetch failed");
  return r.json();
}
export async function getEvents() {
  const r = await fetch(`${BASE}/api/events`);
  if (!r.ok) throw new Error("events fetch failed");
  return r.json();
}
