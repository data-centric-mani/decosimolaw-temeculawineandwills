(() => {
  const nav = document.querySelector("nav"), menu = document.querySelector(".menu");
  menu.addEventListener("click", () => menu.setAttribute("aria-expanded", nav.classList.toggle("open")));
  const boxes = document.querySelectorAll("[data-events]");
  if (!boxes.length) return;
  const firm = ["127.0.0.1", "localhost"].includes(location.hostname) ? "http://127.0.0.1:8770" : "https://www.decosimolaw.com";
  const make = (tag, cls, text) => { const x = document.createElement(tag); if (cls) x.className = cls; if (text) x.textContent = text; return x; };
  const fmt = (d, o) => new Intl.DateTimeFormat("en-US", { timeZone: "America/Los_Angeles", ...o }).format(d);
  fetch(firm + "/events.json").then((r) => (r.ok ? r.json() : Promise.reject(r.status))).then(({ events }) => {
    const coming = events.filter((x) => new Date(x.start) > new Date());
    boxes.forEach((box) => {
      if (!coming.length) { box.querySelector("p").firstChild.textContent = "New dates are being planned. "; return; }
      box.replaceChildren(...coming.slice(0, +box.dataset.events || 9).map((x) => {
        const at = new Date(x.start), row = make("article", "event"), day = make("div", "day", fmt(at, { day: "numeric" })), say = make("div");
        const clock = { hour: "numeric", minute: "2-digit" };
        day.prepend(make("span", "", fmt(at, { month: "short" })));
        day.append(make("span", "", fmt(at, { year: "numeric" })));
        say.append(make("h3", "", x.name),
          make("p", "", fmt(at, { weekday: "long", month: "long", day: "numeric" }) + ", " + fmt(at, clock) + (x.end ? " to " + fmt(new Date(x.end), clock) : "")),
          make("p", "", [x.venue, x.city].filter((v, i, a) => v && a.indexOf(v) === i).join(", ") + (x.note ? ". " + x.note : "")));
        const go = make("a", "btn", !x.open ? "See details" : x.full ? "Join the waitlist" : "Save my seat");
        go.href = firm + "/events?event=" + encodeURIComponent(x.id) + "&source=" + box.dataset.from;
        go.setAttribute("aria-label", go.textContent + ": " + fmt(at, { month: "long", day: "numeric" }));
        row.append(day, say, go);
        return row;
      }));
    });
  }).catch(() => {});   // (the link that was there stays)
})();
