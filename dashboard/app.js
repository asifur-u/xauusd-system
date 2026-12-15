const EXAMPLE = [
  ["Fundamental", 78],
  ["News", 70],
  ["Macro", 80],
  ["Technical", 85],
  ["Institutional", 60],
  ["Entry", 90],
  ["Risk", 75],
];
const BRIEF = ["Macro", "Fundamental", "News", "Institutional", "Technical", "Scores", "Position", "Models", "Lenses", "Next"];
const FEEDS = ["XAUUSD price", "DXY", "Yield", "Calendar", "COT"];

const stage = document.querySelector("#stage");
const toc = document.querySelector("#toc");
let view = "overview";
let mode = "example";

function clock() {
  const now = new Date();
  document.querySelector("#dhaka").textContent = new Intl.DateTimeFormat("en-GB", {
    timeZone: "Asia/Dhaka", hour: "2-digit", minute: "2-digit", second: "2-digit", hourCycle: "h23",
  }).format(now) + " UTC+6";
  document.querySelector("#utc").textContent = new Intl.DateTimeFormat("en-GB", {
    timeZone: "UTC", hour: "2-digit", minute: "2-digit", second: "2-digit", hourCycle: "h23",
  }).format(now) + " UTC";
}

function decision() {
  if (mode === "example") return { word: "Buy", cls: "buy", lede: "Worked example from the scoring spec. The price underneath is not live." };
  if (mode === "none") return { word: "No trade", cls: "", lede: "No trade is a complete answer. Nothing here is a recommendation to force a side." };
  if (mode === "blocked") return { word: "Blocked", cls: "", lede: "A critical feed is missing or stale. There is no green signal." };
  return { word: "Paused", cls: "", lede: "The kill switch is on. Reports can wait. Signals do not go out." };
}

function bars() {
  if (mode !== "example") return "<p class='lede'>Component scores stay hidden until the inputs are live.</p>";
  return `<div class="rows">${EXAMPLE.map(([name, n]) =>
    `<div class="row"><span>${name}</span><div class="track"><i style="width:${n}%"></i></div><strong>${n}</strong></div>`
  ).join("")}</div>`;
}

function vault() {
  const title = mode === "blocked" ? "Feed withheld" : "Live price";
  return `<section class="vault" aria-label="Price">
    <div><p class="kicker">${title}</p><b>DATA UNAVAILABLE</b><p>No source time. No fabricated quote.</p></div>
    <div class="ladder">
      <div class="rung"><span>TP2</span><em>level pending</em></div>
      <div class="rung"><span>TP1</span><em>level pending</em></div>
      <div class="rung"><span>Entry zone</span><em>level pending</em></div>
      <div class="rung"><span>Stop</span><em>level pending</em></div>
    </div>
  </section>`;
}

function overview() {
  const d = decision();
  const score = mode === "example"
    ? `<div class="band"><div><div class="score-num">78<small>/100</small></div><div class="cat">Good · illustration</div></div><p class="lede">Score is signal quality, not a chance of winning.</p></div>`
    : "";
  return `<p class="kicker">XAUUSD · desk</p>
    <div class="hero"><div><h1 class="decision ${d.cls}">${d.word}</h1><p class="lede">${d.lede}</p>${score}</div>${vault()}</div>
    ${bars()}
    <div class="split">
      <article class="card"><h2>Supporting</h2><p>${mode === "example" ? "In the worked example, higher-timeframe structure is the strong leg." : "No evidence until a snapshot exists."}</p></article>
      <article class="card"><h2>Opposing</h2><p>${mode === "example" ? "In that same example, institutional is the weak leg at 60." : "No opposing case until a snapshot exists."}</p></article>
    </div>
    <p class="note">Lot size stays blank without equity from the read-only terminal. Historical win probability remains NOT VALIDATED.</p>`;
}

function signal() {
  return `<p class="kicker">Signal</p><h1 class="decision">One alert</h1>
    <p class="lede">A signal is sent once. A later change is an update with a reason, not a second copy.</p>
    ${vault()}
    <div class="split">
      <article class="card"><h2>Invalidation</h2><p>The price or condition that breaks the thesis. It can arrive before the stop.</p></article>
      <article class="card"><h2>Expiry</h2><p>Four hours, the next critical event, or the session end. Whichever comes first.</p></article>
    </div>`;
}

function score() {
  return `<p class="kicker">Score</p><h1 class="decision ${mode === "example" ? "buy" : ""}">${mode === "example" ? "78" : "—"}</h1>
    <p class="lede">${mode === "example" ? "Illustration. " : ""}Below 70 the category is no trade. Caps keep a high number rare. Missing data never fills a component to 100.</p>
    ${bars()}`;
}

function risk() {
  return `<p class="kicker">Risk</p><h1 class="decision">0.5%</h1>
    <p class="lede">Per trade. The day stops at 1%. The lot is rounded down. Below the minimum lot, the answer is no trade.</p>
    <div class="ladder">
      <div class="rung"><span>Per trade</span><em>0.5%</em></div>
      <div class="rung"><span>Day</span><em>1%</em></div>
      <div class="rung"><span>Lot</span><em>Unavailable</em></div>
      <div class="rung"><span>Equity in the model</span><em>Never sent</em></div>
    </div>`;
}

function health() {
  return `<p class="kicker">Health</p><h1 class="decision">Quiet</h1>
    <p class="lede">A stale critical feed blocks a green signal. The desk says so instead of guessing.</p>
    <div class="health-list">${FEEDS.map((f) => `<div class="feed"><span>${f}</span><span class="pill">DATA UNAVAILABLE</span></div>`).join("")}</div>`;
}

const PAGES = { overview, signal, score, risk, health };

function render() {
  stage.innerHTML = PAGES[view]();
  document.querySelectorAll("[data-view]").forEach((b) => b.classList.toggle("on", b.dataset.view === view));
  document.querySelectorAll("[data-state]").forEach((b) => b.classList.toggle("on", b.dataset.state === mode));
  const active = { overview: 0, signal: 6, score: 5, risk: 6, health: 9 }[view];
  toc.querySelectorAll("li").forEach((li, i) => li.classList.toggle("on", i === active));
}

toc.innerHTML = BRIEF.map((name, i) => `<li><span>${"ABCDEFGHIJ"[i]}</span>${name}</li>`).join("");
document.querySelector(".views").addEventListener("click", (e) => {
  const b = e.target.closest("[data-view]");
  if (!b) return;
  view = b.dataset.view;
  render();
});
document.querySelector(".states").addEventListener("click", (e) => {
  const b = e.target.closest("[data-state]");
  if (!b) return;
  mode = b.dataset.state;
  render();
});
clock();
setInterval(clock, 1000);
render();
