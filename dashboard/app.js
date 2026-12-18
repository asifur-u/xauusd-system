const AJ = {
  A: "A Macro: DATA UNAVAILABLE",
  B: "B Fundamental: DATA UNAVAILABLE",
  C: "C News: DATA UNAVAILABLE",
  D: "D Institutional: DATA UNAVAILABLE",
  E: "E Technical: DATA UNAVAILABLE",
  F: "F Scores: DATA UNAVAILABLE. Score is not a win probability. Historical win probability is NOT VALIDATED.",
  G: "G Position and risk: 0.5% per trade, 1% per day. Lot DATA UNAVAILABLE. No equity in an AI prompt.",
  H: "H Model views: DATA UNAVAILABLE",
  I: "I Philosophy checks: MANUAL TRADING ONLY. This desk never sends an order.",
  J: "J Next update: next UTC hour on the clock.",
};

function utcClock(now) {
  const hh = String(now.getUTCHours()).padStart(2, "0");
  const mm = String(now.getUTCMinutes()).padStart(2, "0");
  return `${hh}:${mm}`;
}

function tick() {
  const now = new Date();
  const hour = document.querySelector("#utc-hour");
  const next = document.querySelector("#next-hour");
  if (hour) hour.textContent = utcClock(now);
  if (next) {
    const n = new Date(now);
    n.setUTCMinutes(0, 0, 0);
    n.setUTCHours(n.getUTCHours() + 1);
    next.textContent = utcClock(n) + " UTC";
  }
}

document.querySelector(".tabs").addEventListener("click", (e) => {
  const b = e.target.closest("[data-tab]");
  if (!b) return;
  const id = b.dataset.tab;
  document.querySelectorAll("[data-tab]").forEach((x) => x.classList.toggle("on", x === b));
  document.querySelectorAll(".page").forEach((p) => {
    const on = p.id === id;
    p.classList.toggle("on", on);
    p.hidden = !on;
  });
});

document.querySelector(".aj-grid").addEventListener("click", (e) => {
  const b = e.target.closest("[data-aj]");
  if (!b) return;
  document.querySelector("#aj-body").textContent = AJ[b.dataset.aj];
});

tick();
setInterval(tick, 1000);
