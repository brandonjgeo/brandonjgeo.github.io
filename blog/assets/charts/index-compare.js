// Line chart for the S&P 500 vs Nasdaq-100 post. Reads the data file that the
// "Refresh index data" GitHub Action keeps current on this site, then draws an
// SVG that follows the blog's light and dark themes. No libraries, no tracking.
(function () {
  var root = document.getElementById("index-compare");
  if (!root) return;

  var SVG = "http://www.w3.org/2000/svg";
  var KEYS = ["sp500", "ndx"];
  var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var plot = root.querySelector(".ic-plot");
  var tip = root.querySelector(".ic-tip");
  var data, dates, series, active = null, hideTip = null;

  function parseDate(s) {
    var p = s.split("-");
    return new Date(Date.UTC(+p[0], +p[1] - 1, +p[2]));
  }
  function longDate(d) {
    return MONTHS[d.getUTCMonth()] + " " + d.getUTCDate() + ", " + d.getUTCFullYear();
  }
  function pct(v, digits) {
    var n = v - 100;
    var s = Math.abs(n).toFixed(digits === undefined ? 1 : digits);
    return (n > 0 ? "+" : n < 0 ? "\u2212" : "") + s + "%";
  }
  function el(name, attrs, parent) {
    var node = document.createElementNS(SVG, name);
    for (var k in attrs) node.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(node);
    return node;
  }
  function niceStep(span, count) {
    var raw = span / count;
    var mag = Math.pow(10, Math.floor(Math.log10(raw)));
    var f = raw / mag;
    return (f <= 1 ? 1 : f <= 2 ? 2 : f <= 2.5 ? 2.5 : f <= 5 ? 5 : 10) * mag;
  }

  function draw() {
    if (!data) return;
    var width = Math.max(280, Math.round(plot.clientWidth));
    var height = Math.round(Math.min(380, Math.max(240, width * 0.58)));
    var wide = width >= 560;
    var m = { top: 14, right: wide ? 136 : 58, bottom: 30, left: 54 };
    var w = width - m.left - m.right;
    var h = height - m.top - m.bottom;

    var lo = Infinity, hi = -Infinity;
    KEYS.forEach(function (k) {
      series[k].forEach(function (v) { if (v < lo) lo = v; if (v > hi) hi = v; });
    });
    lo = Math.min(lo, 100); hi = Math.max(hi, 100);
    var step = niceStep(hi - lo, h < 260 ? 4 : 6);
    var y0 = Math.floor((lo - 100) / step) * step + 100;
    var y1 = Math.ceil((hi - 100) / step) * step + 100;
    var t0 = dates[0].getTime(), t1 = dates[dates.length - 1].getTime();
    function x(i) { return m.left + (dates[i].getTime() - t0) / (t1 - t0) * w; }
    function y(v) { return m.top + (y1 - v) / (y1 - y0) * h; }

    plot.textContent = "";
    var svg = el("svg", {
      viewBox: "0 0 " + width + " " + height, width: width, height: height,
      role: "img", tabindex: "0",
      "aria-label": "Growth of the S&P 500 and the Nasdaq-100 since " + longDate(dates[0]) +
        ". Use the left and right arrow keys to read values."
    }, plot);

    // grid and y-axis labels
    var grid = el("g", { "class": "ic-grid" }, svg);
    for (var v = y0; v <= y1 + 1e-9; v += step) {
      var yy = Math.round(y(v)) + 0.5;
      el("line", { x1: m.left, x2: m.left + w, y1: yy, y2: yy, "class": Math.abs(v - 100) < 1e-9 ? "ic-zero" : "" }, grid);
      el("text", { x: m.left - 8, y: yy, dy: "0.32em", "text-anchor": "end", "class": "ic-axis" }, grid)
        .textContent = pct(v, step < 1 ? 1 : 0);
    }
    // x-axis: one tick at the start of each year
    var startYear = dates[0].getUTCFullYear() + 1, endYear = dates[dates.length - 1].getUTCFullYear();
    var every = w < 320 ? 2 : 1;
    for (var yr = startYear; yr <= endYear; yr += every) {
      var xx = m.left + (Date.UTC(yr, 0, 1) - t0) / (t1 - t0) * w;
      el("line", { x1: xx, x2: xx, y1: m.top + h, y2: m.top + h + 5, "class": "ic-tick" }, grid);
      el("text", { x: xx, y: m.top + h + 20, "text-anchor": "middle", "class": "ic-axis" }, grid).textContent = yr;
    }

    // the two lines
    KEYS.forEach(function (k) {
      var d = "";
      series[k].forEach(function (v, i) { d += (i ? "L" : "M") + x(i).toFixed(1) + "," + y(v).toFixed(1); });
      el("path", { d: d, "class": "ic-line ic-" + k }, svg);
    });

    // end labels, nudged apart if they would overlap
    var last = dates.length - 1;
    var ends = KEYS.map(function (k) { return { k: k, y: y(series[k][last]) }; })
      .sort(function (a, b) { return a.y - b.y; });
    if (ends[1].y - ends[0].y < 16) {
      var mid = (ends[0].y + ends[1].y) / 2;
      ends[0].y = mid - 8; ends[1].y = mid + 8;
    }
    ends.forEach(function (e) {
      el("circle", { cx: x(last), cy: y(series[e.k][last]), r: 3.5, "class": "ic-dot ic-" + e.k }, svg);
      var label = el("text", { x: x(last) + 9, y: e.y, dy: "0.32em", "class": "ic-end" }, svg);
      if (wide) el("tspan", { "class": "ic-end-name" }, label).textContent = data.series[e.k].name + " ";
      el("tspan", { "class": "ic-end-value" }, label).textContent = pct(series[e.k][last], 0);
    });

    // hover and keyboard readout
    var cross = el("line", { y1: m.top, y2: m.top + h, "class": "ic-cross" }, svg);
    var marks = KEYS.map(function (k) { return el("circle", { r: 4.5, "class": "ic-mark ic-" + k }, svg); });
    var hit = el("rect", { x: m.left, y: 0, width: w, height: height, "class": "ic-hit" }, svg);

    function show(i) {
      active = i;
      var px = x(i);
      cross.setAttribute("x1", px); cross.setAttribute("x2", px);
      cross.style.display = marks[0].style.display = marks[1].style.display = "";
      KEYS.forEach(function (k, n) {
        marks[n].setAttribute("cx", px);
        marks[n].setAttribute("cy", y(series[k][i]));
      });
      tip.innerHTML = "";
      var head = document.createElement("div");
      head.className = "ic-tip-date";
      head.textContent = longDate(dates[i]);
      tip.appendChild(head);
      KEYS.slice().sort(function (a, b) { return series[b][i] - series[a][i]; }).forEach(function (k) {
        var row = document.createElement("div");
        row.className = "ic-tip-row";
        var sw = document.createElement("span");
        sw.className = "ic-swatch ic-" + k;
        var name = document.createElement("span");
        name.textContent = data.series[k].name;
        var val = document.createElement("strong");
        val.textContent = pct(series[k][i]);
        row.appendChild(sw); row.appendChild(name); row.appendChild(val);
        tip.appendChild(row);
      });
      tip.hidden = false;
      var tw = tip.offsetWidth;
      var left = px + 14 + tw > width ? px - 14 - tw : px + 14;
      tip.style.left = Math.max(0, left) + "px";
      tip.style.top = m.top + "px";
    }
    function hide() {
      active = null;
      tip.hidden = true;
      cross.style.display = marks[0].style.display = marks[1].style.display = "none";
    }
    function nearest(clientX) {
      var box = svg.getBoundingClientRect();
      var px = (clientX - box.left) * (width / box.width);
      var t = t0 + (px - m.left) / w * (t1 - t0);
      var a = 0, b = last;
      while (b - a > 1) { var c = (a + b) >> 1; if (dates[c].getTime() < t) a = c; else b = c; }
      return Math.abs(dates[a].getTime() - t) < Math.abs(dates[b].getTime() - t) ? a : b;
    }
    hit.addEventListener("pointermove", function (e) { show(nearest(e.clientX)); });
    hit.addEventListener("pointerdown", function (e) { show(nearest(e.clientX)); });
    hit.addEventListener("pointerleave", function (e) { if (e.pointerType === "mouse") hide(); });
    svg.addEventListener("keydown", function (e) {
      var jump = e.shiftKey ? 21 : 1;
      if (e.key === "ArrowLeft") show(Math.max(0, (active === null ? last : active) - jump));
      else if (e.key === "ArrowRight") show(Math.min(last, (active === null ? 0 : active) + jump));
      else if (e.key === "Home") show(0);
      else if (e.key === "End") show(last);
      else if (e.key === "Escape") hide();
      else return;
      e.preventDefault();
    });
    svg.addEventListener("blur", hide);
    hideTip = hide;
    hide();
  }

  function fillTable() {
    var body = root.querySelector(".ic-table tbody");
    if (!body) return;
    body.textContent = "";
    KEYS.forEach(function (k) {
      var v = series[k], peak = v[0], high = 0, worst = 0;
      for (var i = 0; i < v.length; i++) {
        if (v[i] > peak) { peak = v[i]; }
        if (v[i] > v[high]) high = i;
        var dd = v[i] / peak - 1;
        if (dd < worst) worst = dd;
      }
      var cells = [
        data.series[k].name,
        pct(v[v.length - 1]),
        pct(v[high]) + " on " + longDate(dates[high]),
        "\u2212" + Math.abs(worst * 100).toFixed(1) + "%"
      ];
      var tr = document.createElement("tr");
      cells.forEach(function (text, n) {
        var cell = document.createElement(n ? "td" : "th");
        if (!n) cell.scope = "row";
        cell.textContent = text;
        tr.appendChild(cell);
      });
      body.appendChild(tr);
    });
  }

  function fillNotes() {
    var start = parseDate(data.start), end = parseDate(data.end);
    document.querySelectorAll("[data-ic]").forEach(function (node) {
      var field = node.getAttribute("data-ic");
      if (field === "start") node.textContent = longDate(start);
      if (field === "end") node.textContent = longDate(end);
      if (field === "updated" && data.updated) node.textContent = longDate(parseDate(data.updated.slice(0, 10)));
    });
  }

  fetch(root.getAttribute("data-src"), { cache: "no-cache" })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (json) {
      data = json;
      dates = json.dates.map(parseDate);
      series = json.values;
      root.classList.add("ic-ready");
      fillNotes();
      fillTable();
      draw();
      var timer;
      // A tap outside the chart closes the readout on touch screens.
      document.addEventListener("pointerdown", function (e) {
        if (hideTip && !plot.contains(e.target)) hideTip();
      });
      window.addEventListener("resize", function () { clearTimeout(timer); timer = setTimeout(draw, 120); });
    })
    .catch(function () {
      plot.textContent = "The chart data couldn't be loaded. Try refreshing the page.";
      plot.classList.add("ic-error");
    });
})();
