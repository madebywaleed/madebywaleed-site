/* LmarSys web demo. Stands in for the phone app's local server: every number is made up in your
   browser and nothing is sent anywhere. Loaded before the app's own scripts. */
(function () {
  "use strict";

  // sample place and weather, answered locally (the stored values of this site are left untouched)
  var STORE = {
    lmarsysLoc: JSON.stringify({ name: "Sample city", lat: 0, lon: 0 }),
    lmarsysKwp: "6"
  };
  var realGet = Storage.prototype.getItem, realSet = Storage.prototype.setItem;
  Storage.prototype.getItem = function (k) {
    if (String(k).indexOf("lmarsys") === 0) return STORE[k] === undefined ? null : STORE[k];
    return realGet.call(this, k);
  };
  Storage.prototype.setItem = function (k, v) {
    if (String(k).indexOf("lmarsys") === 0) return;
    return realSet.call(this, k, v);
  };

  var PEAK_LOAD = 4200, V_MIN = 50.4, V_MAX = 55.2;

  // three situations, 12 s each: charging from solar, helped by battery and grid, exporting
  var SCENES = [
    { pv: 4300, load: 2400, batt: -1700, grid: 200, volt: 53.6, soc: 76 },
    { pv: 1500, load: 3100, batt: 1100, grid: 500, volt: 52.1, soc: 61 },
    { pv: 4700, load: 1900, batt: -900, grid: -1900, volt: 54.5, soc: 93 }
  ];
  function wobble(v, amount, t, seed) { return v + Math.round(Math.sin(t / 2100 + seed) * amount); }
  function telemetry() {
    var t = Date.now(), s = SCENES[Math.floor(t / 12000) % SCENES.length];
    var pv = wobble(s.pv, 90, t, 1), load = wobble(s.load, 70, t, 2), batt = wobble(s.batt, 40, t, 3);
    var grid = wobble(s.grid, 30, t, 4), pv1 = Math.round(pv * 0.52);
    return {
      status: "online", error: null, age_s: 1,
      pv: { total_w: pv, pv1: { power_w: pv1 }, pv2: { power_w: pv - pv1 } },
      battery: { soc_pct: s.soc, voltage_v: s.volt + Math.sin(t / 3000) * 0.1, power_w: batt, state: batt < 0 ? "charging" : "discharging" },
      grid: { power_w: grid, voltage_v: 229.6, frequency_hz: 49.98, state: grid < 0 ? "exporting" : "importing" },
      load: { power_w: load },
      inverter: { temperature_c: 42.3 },
      energy: { daily_pv_kwh: 17.4 }
    };
  }

  function stats() {
    var s = window.LmarAnalytics.demoStats("1d");
    s.totals.batt_v_min = V_MIN;
    s.totals.batt_v_max = V_MAX;
    s.totals.peak_load_w = Math.max(s.totals.peak_load_w, PEAK_LOAD);
    return s;
  }

  function reply(data) {
    return Promise.resolve({ ok: true, json: function () { return Promise.resolve(data); } });
  }
  var realFetch = window.fetch;
  window.fetch = function (url, opts) {
    var u = String(url);
    if (u.indexOf("/api/config") === 0) return reply({ configured: true });
    if (u.indexOf("/api/stats") === 0) return reply(stats());
    if (u.indexOf("https://api.open-meteo.com/") === 0) return reply({ current: { temperature_2m: 27, weather_code: 1, is_day: 1 } });
    return realFetch.call(window, url, opts);
  };

  window.EventSource = function () {
    var self = this, listener = null;
    function send() { if (listener) listener({ data: JSON.stringify(telemetry()) }); }
    this.addEventListener = function (name, fn) {
      if (name !== "telemetry") return;
      listener = fn;
      setTimeout(function () { if (self.onopen) self.onopen(); send(); }, 50);
      setInterval(function () { if (!document.hidden) send(); }, 3000);
    };
    this.close = function () { listener = null; };
  };

  // inside the phone frame the page scrolls like a phone, without a desktop scrollbar
  var css = document.createElement("style");
  css.textContent = "html{scrollbar-width:none}::-webkit-scrollbar{width:0;height:0}" +
    // the frame is narrower than any phone on small screens: leave the weather out of the top bar there
    "@media (max-width:359px){header .wxhead{display:none}}";
  (document.head || document.documentElement).appendChild(css);

  // the settings screen belongs to the phone app
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href="/setup.html"]');
    if (a) e.preventDefault();
  }, true);
})();
