// SahakarSeva prototype: plain JavaScript, no framework. Each screen is a render function.
const ICON = {
  bolt: '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
  drop: '<path d="M12 3s6 7 6 11a6 6 0 0 1-12 0c0-4 6-11 6-11z"/>',
  saw: '<path d="M3 17 17 3l4 4L7 21H3z"/><path d="M8 12l2 2M11 9l2 2M14 6l2 2"/>',
  brush: '<path d="M18 3l3 3-8 8-3-3z"/><path d="M9 14c-3 0-4 2-4 4s-2 3-2 3 6 1 8-2 1-5-2-5z"/>',
  home: '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/>',
  heart: '<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>',
  wheel: '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="2"/><path d="M12 4v6M5 15l5-2M19 15l-5-2"/>',
  leaf: '<path d="M5 19c0-9 5-14 15-14 0 10-5 15-14 15"/><path d="M5 19 13 11"/>',
  shield: '<path d="M12 3 5 6v5c0 5 3 8 7 10 4-2 7-5 7-10V6z"/><path d="m9 12 2 2 4-4"/>',
  pin: '<path d="M12 21s-6-6-6-11a6 6 0 0 1 12 0c0 5-6 11-6 11z"/><circle cx="12" cy="10" r="2"/>',
  clock: '<circle cx="12" cy="12" r="8"/><path d="M12 8v4l3 2"/>',
  phone: '<path d="M5 4h4l2 5-2 1a11 11 0 0 0 5 5l1-2 5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
  star: '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
  alert: '<path d="M12 4 2 20h20z"/><path d="M12 10v4M12 17v.5"/>',
};
const icon = (k, cls = "") => `<svg class="ic ${cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${ICON[k]}</svg>`;
const rupee = (n) => "₹" + Math.round(n).toLocaleString("en-IN");

// ---------------------------------------------------------------- state
const state = {
  service: "PLUMBER",
  slot: SLOTS[0],
  hours: 2,
  emergency: false,
  lang: "EN",
  step: 2, // index in TRACK_STEPS
  stars: 0,
  offerTaken: null,
};
const TRACK_STEPS = ["Requested", "Worker assigned", "On the way", "Working", "Completed"];

function fare() {
  const svc = SERVICES.find((s) => s.id === state.service);
  const labour = svc.rate * state.hours + (state.emergency ? 150 : 0);
  const coopFee = Math.round(labour * 0.05);   // runs the society
  const welfare = Math.round(labour * 0.02);   // worker welfare + insurance
  const material = 85;
  return { svc, labour, coopFee, welfare, material, total: labour + coopFee + welfare + material, workerGets: labour };
}

// ---------------------------------------------------------------- shared pieces
const phone = (inner, title = "") => `
  <div class="phone"><div class="notch"></div>
    <div class="statusbar"><span>9:41</span><span>${title}</span><span>4G ▮▮▮</span></div>
    <div class="screen">${inner}</div></div>`;

const appHeader = (sub) => `
  <header class="apphead">
    <div class="brand"><span class="mark">S</span><div><b>SahakarSeva</b><small>${sub}</small></div></div>
    <div class="lang">${["EN", "ಕನ್ನಡ", "हिंदी"].map((l) => `<button class="${state.lang === l ? "on" : ""}" data-lang="${l}">${l}</button>`).join("")}</div>
  </header>`;

const societyBadge = (key) => `<span class="badge soc">${icon("shield")}${SOCIETIES[key].name.replace(" Labour Cooperative Society", " LCS")}</span>`;

// ---------------------------------------------------------------- screens
function home() {
  const tiles = SERVICES.map((s) => `
    <button class="tile ${s.id === state.service ? "sel" : ""}" data-svc="${s.id}">
      ${icon(s.icon)}<b>${state.lang === "ಕನ್ನಡ" ? s.kn : s.name}</b><small>from ${rupee(s.rate)}/h</small>
    </button>`).join("");
  return phone(`
    ${appHeader("Basavanagudi, Bengaluru 560004")}
    <section class="hero">
      <p class="eyebrow">Run by labour cooperatives, not a private aggregator</p>
      <h1>Verified help from<br>your neighbourhood society</h1>
      <p class="fine">Every worker is a member of a registered labour cooperative. 90% of what you pay goes to them.</p>
    </section>
    <div class="grid">${tiles}</div>
    <a class="emergency" href="#book" data-emergency="1">${icon("alert")}<span><b>Emergency</b> · burst pipe, power failure<br><small>Worker in about 30 min · +₹150</small></span></a>
    <a class="cta" href="#book">Book ${SERVICES.find((s) => s.id === state.service).name}</a>
  `, "Home");
}

function book() {
  const f = fare();
  return phone(`
    ${appHeader("Booking · step 1 of 2")}
    <h2 class="pagetitle">${f.svc.name}${state.emergency ? ' <span class="pill red">Emergency</span>' : ""}</h2>
    <label class="lbl">${icon("pin")} Address</label>
    <div class="field">14, 2nd Cross, Gandhi Bazaar, Basavanagudi</div>
    <label class="lbl">${icon("clock")} Slot</label>
    <div class="chips">${SLOTS.map((s) => `<button class="chip ${s === state.slot ? "on" : ""}" data-slot="${s}">${s}</button>`).join("")}</div>
    <label class="lbl">Estimated hours</label>
    <div class="stepper"><button data-h="-1">−</button><b>${state.hours} h</b><button data-h="1">+</button></div>
    <div class="bill">
      <div class="row"><span>Labour (${rupee(f.svc.rate)} × ${state.hours} h${state.emergency ? " + emergency" : ""})</span><b>${rupee(f.labour)}</b></div>
      <div class="row"><span>Material (estimate)</span><b>${rupee(f.material)}</b></div>
      <div class="row"><span>Society running fee 5%</span><b>${rupee(f.coopFee)}</b></div>
      <div class="row"><span>Worker welfare &amp; insurance 2%</span><b>${rupee(f.welfare)}</b></div>
      <div class="row total"><span>You pay (estimate)</span><b>${rupee(f.total)}</b></div>
      <p class="fair">${icon("shield")} ${rupee(f.workerGets)} of this goes straight to the worker's wallet.</p>
    </div>
    <a class="cta" href="#track">Confirm booking</a>
  `, "Book");
}

function track() {
  const w = WORKERS[0];
  const steps = TRACK_STEPS.map((t, i) => `<li class="${i < state.step ? "done" : i === state.step ? "now" : ""}"><span></span>${t}</li>`).join("");
  return phone(`
    ${appHeader("Booking SS-24102")}
    <div class="map"><div class="road r1"></div><div class="road r2"></div><div class="dot me"></div><div class="dot him"></div><span class="eta">${w.km} km · 9 min away</span></div>
    <div class="worker">
      <div class="avatar">MR</div>
      <div><b>${w.name}</b><small>${icon("star", "tiny")} ${w.rating} · ${w.jobs} jobs · speaks ${w.lang}</small>${societyBadge(w.society)}</div>
      <a class="call" href="#track">${icon("phone")}</a>
    </div>
    <div class="cert">${icon("shield")} Skill certificate: <b>${w.cert}</b> · member since ${w.since}</div>
    <ol class="steps">${steps}</ol>
    <div class="otp"><span>Share this code only when the worker reaches your door</span><b>4 8 1 7</b></div>
    <a class="cta ghost" href="#pay">Job done? Go to payment →</a>
  `, "Track");
}

function pay() {
  const f = fare();
  const stars = [1, 2, 3, 4, 5].map((n) => `<button class="st ${n <= state.stars ? "on" : ""}" data-star="${n}">${icon("star")}</button>`).join("");
  return phone(`
    ${appHeader("Invoice INV-SS-24102")}
    <h2 class="pagetitle">Job completed</h2>
    <p class="fine">Manjunath R. finished at 5:52 pm · 1 h 50 min</p>
    <div class="bill">
      <div class="row"><span>Labour</span><b>${rupee(f.labour)}</b></div>
      <div class="row"><span>Material: 1 × ½" ball valve, Teflon tape</span><b>${rupee(f.material)}</b></div>
      <div class="row"><span>Society fee</span><b>${rupee(f.coopFee)}</b></div>
      <div class="row"><span>Welfare &amp; insurance</span><b>${rupee(f.welfare)}</b></div>
      <div class="row total"><span>Total</span><b>${rupee(f.total)}</b></div>
    </div>
    <div class="paymodes"><button class="on">UPI</button><button>Card</button><button>Cash to worker</button></div>
    <a class="cta" href="#pay" data-paid="1">Pay ${rupee(f.total)}</a>
    <div class="rate"><b>How was the work?</b><div class="stars">${stars}</div>
      <div class="chips small">${["On time", "Clean work", "Explained the problem", "Fair material cost"].map((t) => `<button class="chip">${t}</button>`).join("")}</div></div>
  `, "Pay");
}

function worker() {
  const w = WORKERS[0];
  const offer = state.offerTaken === null ? `
    <div class="offer">
      <div class="offer-top"><span class="pill">New job · 58 s</span><b>${rupee(480)} labour</b></div>
      <h3>Plumbing · leaking tap and valve</h3>
      <p>${icon("pin")} Gandhi Bazaar, 1.4 km · ${icon("clock")} Today 4:00 pm</p>
      <div class="two"><button class="btn line" data-offer="no">Decline</button><button class="btn" data-offer="yes">Accept</button></div>
    </div>` : `<div class="offer taken">${state.offerTaken ? "Accepted. The customer has been told you are on the way." : "Declined. The job has gone to the next nearest worker."}</div>`;
  return phone(`
    <header class="apphead dark"><div class="brand"><span class="mark">S</span><div><b>SahakarSeva Worker</b><small>${w.name} · ${w.id}</small></div></div><span class="online">● Available</span></header>
    ${offer}
    <div class="wallet">
      <div><small>This month's wages</small><b>${rupee(18640)}</b><small>31 jobs · paid every Friday</small></div>
      <div><small>Welfare fund</small><b>${rupee(2310)}</b><small>2% of every job</small></div>
    </div>
    <div class="insure">${icon("shield")}<div><b>Accident cover ₹2,00,000 active</b><small>Policy via the federation · renews Mar 2027</small></div></div>
    <h4 class="sub">Today</h4>
    <ul class="jobs">
      <li><span>10:00</span><div><b>Tank cleaning</b><small>Hanumanthanagar · paid</small></div><b>${rupee(720)}</b></li>
      <li><span>13:30</span><div><b>Kitchen sink block</b><small>NR Colony · paid</small></div><b>${rupee(360)}</b></li>
    </ul>
  `, "Worker");
}

function admin() {
  const max = Math.max(...DEMAND.map((d) => d.next));
  const statusClass = { IN_SERVICE: "blue", ASSIGNED: "blue", AWAITING_PAYMENT: "amber", CLOSED: "green", DISPUTED: "red" };
  return `
  <div class="desk">
    <aside class="side">
      <div class="brand light"><span class="mark">S</span><div><b>SahakarSeva</b><small>Cooperative console</small></div></div>
      <nav><a class="on">Overview</a><a>Bookings</a><a>Members (64)</a><a>Verification <i>3</i></a><a>Wages &amp; welfare</a><a>Reports</a></nav>
      <div class="soc-card"><small>Signed in as</small><b>K. Nagaraj, Secretary</b><small>${SOCIETIES.BLC.name}<br>Reg. ${SOCIETIES.BLC.reg}</small></div>
    </aside>
    <section class="main">
      <div class="top"><h1>Overview · Thursday, 3 Dec</h1><span class="fine">Federation: Bengaluru Urban Labour Cooperative Federation</span></div>
      <div class="kpis">
        <div><small>Bookings today</small><b>57</b><span class="up">+12% vs last Thu</span></div>
        <div><small>Members working now</small><b>38 / 64</b><span>59% utilisation</span></div>
        <div><small>Wages released this week</small><b>${rupee(214300)}</b><span>to 61 members</span></div>
        <div><small>Avg. customer rating</small><b>4.6</b><span>from 412 reviews</span></div>
      </div>
      <div class="cols">
        <div class="card warn">
          <h3>${icon("alert")} Needs a manual assignment</h3>
          ${ESCALATIONS.map((e) => `<div class="esc"><div><b>${e.id} · ${e.service}</b><small>${e.area} · waiting ${e.wait} · ${e.reason}</small></div><button class="btn sm">Assign</button></div>`).join("")}
        </div>
        <div class="card">
          <h3>${icon("shield")} Worker verification queue</h3>
          ${PENDING_VERIFICATION.map((p) => `<div class="esc"><div><b>${p.name} · ${p.service}</b><small>${p.doc} · ${p.submitted}</small></div><div class="two"><button class="btn sm line">Reject</button><button class="btn sm">Verify</button></div></div>`).join("")}
        </div>
        <div class="card">
          <h3>Demand forecast · next 7 days</h3>
          ${DEMAND.map((d) => `<div class="bar"><span>${d.s}</span><div class="track"><i class="now" style="width:${(d.now / max) * 100}%"></i><i class="next" style="width:${(d.next / max) * 100}%"></i></div><b>${d.next}</b></div>`).join("")}
          <p class="legend"><i class="now"></i>this week <i class="next"></i>forecast</p>
        </div>
      </div>
      <div class="card">
        <h3>Recent bookings</h3>
        <table><thead><tr><th>Booking</th><th>Customer</th><th>Service</th><th>Worker</th><th>Status</th><th class="r">Amount</th></tr></thead>
        <tbody>${BOOKINGS.map((b) => `<tr><td>${b.id}</td><td>${b.customer}</td><td>${b.service}</td><td>${b.worker}</td><td><span class="pill ${statusClass[b.status]}">${b.status.replace("_", " ").toLowerCase()}</span></td><td class="r">${rupee(b.amount)}</td></tr>`).join("")}</tbody></table>
      </div>
    </section>
  </div>`;
}

// ---------------------------------------------------------------- router + events
const ROUTES = { home, book, track, pay, worker, admin };
function render() {
  const key = (location.hash || "#home").slice(1);
  const view = ROUTES[key] || home;
  const stage = document.getElementById("stage");
  stage.className = key === "admin" ? "wide" : "";
  stage.innerHTML = view();
  document.querySelectorAll(".demo-bar a").forEach((a) => a.classList.toggle("on", a.getAttribute("href") === "#" + key));
}
document.addEventListener("click", (e) => {
  const t = e.target.closest("button, a");
  if (!t) return;
  const d = t.dataset;
  if (d.svc) { state.service = d.svc; state.emergency = false; }
  if (d.emergency) { state.emergency = true; }
  if (d.slot) state.slot = d.slot;
  if (d.h) state.hours = Math.min(8, Math.max(1, state.hours + Number(d.h)));
  if (d.lang) state.lang = d.lang;
  if (d.star) state.stars = Number(d.star);
  if (d.offer) state.offerTaken = d.offer === "yes";
  if (d.paid) { t.textContent = "Paid ✓ · receipt sent on SMS"; t.classList.add("paid"); return; }
  if (t.tagName === "BUTTON") render();
});
window.addEventListener("hashchange", render);
if (new URLSearchParams(location.search).has("shot")) document.getElementById("demoBar").style.display = "none";
render();
