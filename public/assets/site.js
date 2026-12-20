/* Thoughtner public site v0.11. The two outside scripts, analytics and the bot check, are in the page head. */
(function () {
  var d = document.documentElement;

  // Intro: the wordmark assembles, then the hero comes in. Skipped when the visitor asks for reduced motion.
  if (d.classList.contains("intro-on")) setTimeout(function () { d.classList.add("go"); }, 5300);

  // Dark and light. The choice is kept on this device only.
  var tg = document.querySelector(".tg");
  if (tg) tg.addEventListener("click", function () {
    var t = d.dataset.t === "light" ? "dark" : "light";
    d.dataset.t = t;
    try { localStorage.setItem("thoughtner-site:theme", t); } catch (e) {}
  });

  // Phone and tablet menu.
  var dw = document.getElementById("drawer"), bur = document.querySelector(".bur");
  function menu(open) { dw.classList.toggle("open", open); bur.setAttribute("aria-expanded", open); }
  if (dw && bur) {
    bur.addEventListener("click", function () { menu(true); });
    dw.addEventListener("click", function (e) { if (e.target.closest(".x, .dw-bg, a[href]")) menu(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") menu(false); });
  }

  // Titles come in a word at a time, left to right. Only when motion is allowed; the text itself is unchanged.
  if (d.classList.contains("mo")) document.querySelectorAll("h1, h2:not(.legal h2)").forEach(function (t) {
    var k = 0, nodes = [], w = document.createTreeWalker(t, NodeFilter.SHOW_TEXT);
    while (w.nextNode()) nodes.push(w.currentNode);
    nodes.forEach(function (n) {
      if (n.parentNode.classList.contains("d") || !n.nodeValue.trim()) return;
      var f = document.createDocumentFragment();
      n.nodeValue.split(/(\s+)/).forEach(function (part) {
        if (!part) return;
        if (/^\s+$/.test(part)) { f.appendChild(document.createTextNode(" ")); return; }
        var s = document.createElement("span"); s.className = "w"; s.style.setProperty("--w", k++); s.textContent = part; f.appendChild(s);
      });
      n.parentNode.replaceChild(f, n);
    });
    // A full stop stays with the word before it, so a line never starts with one.
    t.querySelectorAll(".d").forEach(function (dot) { var p = dot.previousSibling; if (p && p.nodeType === 1 && p.classList.contains("w")) p.appendChild(dot); });
    t.classList.add("ttl", "io");
  });

  // Scroll reveals.
  var els = document.querySelectorAll(".rv, .io");
  if (d.classList.contains("mo") && "IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -12% 0px", threshold: 0.15 });
    els.forEach(function (el) { io.observe(el); });
  } else els.forEach(function (el) { el.classList.add("in"); });

  // Early-access form: sent to the host's form handler. Nothing is stored in the browser.
  var f = document.querySelector("form.ea"), msg = document.querySelector(".ea-msg");
  if (f) f.addEventListener("submit", function (e) {
    e.preventDefault();
    fetch("/", { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" }, body: new URLSearchParams(new FormData(f)).toString() })
      .then(function (r) { if (!r.ok) throw 0; f.hidden = true; msg.textContent = "You're on the list."; })
      .catch(function () { msg.textContent = "That didn't go through. Please try again."; });
  });
})();

// v0.31: live founding-seat count (Pricing). The count comes from /api/seats.json.
(function () {
  var box = document.querySelector("[data-seats]"); if (!box) return;
  var n = box.querySelector("[data-n]"), s = box.querySelector("[data-s]"), cells = box.querySelectorAll(".sl-g li");
  fetch("/api/seats.json", { cache: "no-store" }).then(function (r) { return r.json(); }).then(function (j) {
    if (!j || !j.ok) throw 0;
    n.textContent = j.taken;
    for (var i = 0; i < cells.length; i++) cells[i].classList.toggle("on", i < j.taken);
    s.textContent = j.taken >= j.total ? "[ Live ] All 50 founding seats are taken." : "[ Live ] Counts each completed payment. " + (j.total - j.taken) + " left.";
  }).catch(function () { s.textContent = "[ Live ] The count is unavailable right now."; });
})();
