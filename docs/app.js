/* xojiriHEN site: console detection, command builder, copy buttons. */
(function () {
  "use strict";

  var ua = navigator.userAgent || "";
  var model = /PlayStation 5/i.test(ua) ? "PS5" : (/PlayStation 4/i.test(ua) ? "PS4" : "");
  var fw = (ua.match(/PlayStation (?:4|5)\/([0-9.]+)/i) || [])[1] || "";

  var line = document.getElementById("console-line");
  if (line && model) {
    line.textContent = model + (fw ? " " + fw : "") + " detectee. Cette page est faite pour toi : ouvre l'onglet Lancer.";
  }

  var detect = document.getElementById("detect");
  if (detect) {
    if (model) {
      detect.textContent = model + (fw ? " " + fw : "") + " detectee";
      detect.className = "detect ok";
    } else {
      detect.textContent = "Aucune console detectee sur cette page. C'est normal depuis un PC.";
    }
  }

  var ip = document.getElementById("ip");
  var sel = document.getElementById("model");
  var cmd = document.getElementById("cmd");
  if (sel && model) sel.value = model;

  function addr() {
    var v = (ip && ip.value ? ip.value : "").trim();
    return v || "192.168.1.50";
  }
  function elf() {
    return "xojiriHEN-" + (sel ? sel.value : "PS4") + ".elf";
  }
  function build() {
    if (!cmd) return "";
    return "nc " + addr() + " 9021 < " + elf();
  }
  function buildPy() {
    return "python3 tools/send_payload.py " + addr() + " " + elf();
  }

  function refresh() {
    if (cmd) cmd.textContent = build();
  }

  if (ip) ip.addEventListener("input", refresh);
  if (sel) sel.addEventListener("change", refresh);
  refresh();

  function copy(text, button) {
    var done = function () {
      if (!button) return;
      var label = button.textContent;
      button.textContent = "Copie !";
      setTimeout(function () { button.textContent = label; }, 1400);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, function () { fallback(text, done); });
    } else {
      fallback(text, done);
    }
  }

  function fallback(text, done) {
    var area = document.createElement("textarea");
    area.value = text;
    area.setAttribute("readonly", "");
    area.style.position = "fixed";
    area.style.opacity = "0";
    document.body.appendChild(area);
    area.select();
    try { document.execCommand("copy"); } catch (e) {}
    document.body.removeChild(area);
    done();
  }

  var c1 = document.getElementById("copy");
  if (c1) c1.addEventListener("click", function () { copy(build(), c1); });

  var c2 = document.getElementById("copy-py");
  if (c2) c2.addEventListener("click", function () { copy(buildPy(), c2); });
})();
