"use strict";
const $ = (id) => document.getElementById(id);
const input = $("input");
const pageSize = 50;
let rows = [],
  page = 0,
  filter = "All",
  pending = null;

function element(tag, text, className) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (className) node.className = className;
  return node;
}

function statusIcon(valid) {
  const ns = "http://www.w3.org/2000/svg";
  const icon = document.createElementNS(ns, "svg");
  icon.setAttribute("class", "icon");
  icon.setAttribute("aria-hidden", "true");
  const use = document.createElementNS(ns, "use");
  use.setAttribute("href", valid ? "#i-circle-check" : "#i-circle-x");
  icon.append(use);
  return icon;
}

function showMessage(text = "") {
  $("message").hidden = !text;
  $("message").textContent = text;
}

let lineCount = 5;
function updateGutter() {
  const first = Math.floor(input.scrollTop / 29);
  const gutter = $("numbers");
  gutter.textContent = Array.from({ length: 9 }, (_, i) =>
    first + i < lineCount ? first + i + 1 : "",
  ).join("\n");
  gutter.scrollTop = input.scrollTop % 29;
}

function sync() {
  pending?.abort();
  pending = null;
  rows = [];
  const lines = input.value.split("\n");
  const count = lines.reduce((n, line) => n + Number(!!line.trim()), 0);
  $("count").textContent =
    count.toLocaleString("en-IN") +
    (count === 1 ? " identifier" : " identifiers");
  lineCount = Math.max(5, lines.length);
  $("numbers").style.width =
    Math.max(0, String(lineCount).length * 8 + 18) + "px";
  updateGutter();
  $("results").hidden = true;
  $("rows").replaceChildren();
  $("formats").hidden = false;
  $("clear").disabled = !input.value.length;
  $("submit").disabled =
    !count || lines.length > 20000 || input.value.length > 2000000;
  $("submit").firstElementChild.textContent = "Check identifiers";
  $("live").textContent = "";
  showMessage(
    count && $("submit").disabled
      ? "Split the list into batches of up to 20,000 lines and 2 million characters."
      : "",
  );
}

input.addEventListener("input", sync);
input.addEventListener("scroll", updateGutter);
input.addEventListener("keydown", (e) => {
  if ((e.ctrlKey || e.metaKey) && e.key === "Enter" && !$("submit").disabled) {
    e.preventDefault();
    $("checker").requestSubmit();
  }
});
$("sample").onclick = () => {
  input.value =
    "L17110MH1973PLC019786\nU62099KA2024PTC194183\nAAA-1234\nU74140DL2015OPC284935\nABC-12O4";
  sync();
  input.focus();
};
$("clear").onclick = () => {
  input.value = "";
  sync();
  input.focus();
};
$("help").onclick = () => $("guide").showModal();
$("close").onclick = () => $("guide").close();
$("theme").onclick = () => {
  const dark = document.documentElement.classList.toggle("dark");
  $("theme").setAttribute(
    "aria-label",
    dark ? "Switch to light theme" : "Switch to dark theme",
  );
};
function fix(line) {
  const lines = input.value.split("\n");
  const start = lines.slice(0, line - 1).reduce((s, t) => s + t.length + 1, 0);
  input.focus({ preventScroll: true });
  input.setSelectionRange(start, start + lines[line - 1].length);
  input.scrollTop = (line - 3) * parseFloat(getComputedStyle(input).lineHeight);
  input.scrollLeft = 0;
  input.scrollIntoView({ block: "center" });
}

function renderRow(row) {
  const tr = element("tr");
  const badge = element(
    "span",
    row.valid ? "Valid" : "Invalid",
    row.valid ? "badge" : "badge bad",
  );
  badge.prepend(statusIcon(row.valid));
  const status = element("td");
  status.append(badge);
  tr.append(element("td", row.line), element("td", row.identifier), status);
  if (row.valid) {
    const d = row.data;
    for (const [label, value] of [
      ["Entity", d.entity],
      ["Listing", d.listing ?? "Not applicable"],
      ["State", d.state ?? "Not encoded"],
      ["Year", d.year ?? "Not encoded"],
      ["Company type", d.companyType],
    ]) {
      const cell = element("td", value);
      cell.dataset.label = label;
      tr.append(cell);
    }
  } else {
    const details = element("td", undefined, "problems");
    details.colSpan = 5;
    for (const err of row.errors) details.append(element("p", err.message));
    const button = element("button", "Fix line " + row.line);
    button.onclick = () => fix(row.line);
    details.append(button);
    tr.append(details);
  }
  return tr;
}

function render() {
  const filtered = rows.filter(
    (r) => filter === "All" || r.valid === (filter === "Valid"),
  );
  const start = page * pageSize;
  $("rows").replaceChildren(
    ...filtered.slice(start, start + pageSize).map(renderRow),
  );
  $("noRows").hidden = filtered.length > 0;
  $("pager").hidden = filtered.length <= pageSize;
  $("range").textContent =
    start +
    1 +
    "–" +
    Math.min(filtered.length, start + pageSize) +
    " of " +
    filtered.length;
  $("prev").disabled = page === 0;
  $("next").disabled = start + pageSize >= filtered.length;
  for (const tab of $("tabs").children)
    tab.setAttribute("aria-pressed", String(tab.dataset.filter === filter));
  $("live").textContent =
    filtered.length + " results. " + filter + " filter. Page " + (page + 1);
}
function showResults(data) {
  rows = data;
  filter = "All";
  page = 0;
  const valid = rows.reduce((sum, row) => sum + Number(row.valid), 0);
  $("tabs").replaceChildren();
  for (const [name, count] of [
    ["All", rows.length],
    ["Valid", valid],
    ["Invalid", rows.length - valid],
  ]) {
    const button = element("button", name + " (" + count + ")");
    button.dataset.filter = name;
    button.onclick = () => {
      filter = name;
      page = 0;
      render();
    };
    $("tabs").append(button);
  }
  $("formats").hidden = true;
  $("results").hidden = false;
  render();
  $("resultTitle").focus({ preventScroll: true });
  $("results").scrollIntoView({ block: "start" });
}
for (const [id, delta] of [
  ["prev", -1],
  ["next", 1],
]) {
  $(id).onclick = () => {
    page += delta;
    render();
    $("results").scrollIntoView({ block: "start" });
  };
}
$("checker").onsubmit = async (e) => {
  e.preventDefault();
  if ($("submit").disabled || pending) return;
  const controller = new AbortController();
  pending = controller;
  $("submit").disabled = true;
  showMessage();
  const lines = input.value.split("\n");
  const data = [];
  try {
    // Keep requests small enough for serverless hosts. Assemble results atomically.
    for (let offset = 0; offset < lines.length;) {
      let end = Math.min(offset + 500, lines.length);
      let body;
      while (true) {
        body = JSON.stringify({
          input: lines.slice(offset, end).join("\n"),
          offset,
        });
        if (new Blob([body]).size <= 256 * 1024) break;
        if (end - offset === 1)
          throw Error(
            "Line " +
              (offset + 1) +
              " exceeds 256 KiB. Use one identifier per line.",
          );
        end = offset + Math.floor((end - offset) / 2);
      }
      $("submit").firstElementChild.textContent =
        lines.length > 500
          ? "Checking " + end + " / " + lines.length
          : "Checking…";
      const response = await fetch("/api/validate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body,
        signal: controller.signal,
      });
      const json = await response.json();
      if (!response.ok)
        throw Error(json.error || "Server error. Please retry.");
      if (controller !== pending) return;
      data.push(...json.results);
      offset = end;
    }
    showResults(data);
  } catch (err) {
    if (controller === pending)
      showMessage(
        err instanceof TypeError || err instanceof SyntaxError
          ? "Could not reach the checker. Your input is still here. Please retry."
          : err.message,
      );
  } finally {
    if (controller === pending) {
      $("submit").disabled = false;
      $("submit").firstElementChild.textContent = "Check identifiers";
      pending = null;
    }
  }
};

$("export").onclick = () => {
  function quote(value) {
    let s = String(value ?? "");
    if (/^[\s]*[=+\-@]/.test(s)) s = "'" + s;
    return '"' + s.replaceAll('"', '""') + '"';
  }
  const table = [
    [
      "Line",
      "Identifier",
      "Status",
      "Entity",
      "Listing",
      "State",
      "Year",
      "Company type",
      "Errors",
    ],
  ];
  for (const r of rows) {
    const d = r.data || {};
    table.push([
      r.line,
      r.identifier,
      r.valid ? "Valid" : "Invalid",
      d.entity,
      d.listing,
      d.state,
      d.year,
      d.companyType,
      r.errors.map((e) => e.message).join(" | "),
    ]);
  }
  const csv = table.map((r) => r.map(quote).join(",")).join("\r\n");
  const a = element("a");
  a.href = URL.createObjectURL(
    new Blob(["\uFEFF", csv], { type: "text/csv;charset=utf-8" }),
  );
  a.download = "identifier-results.csv";
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
};
sync();

// Avoid the browser's expensive per-line editing work for a very large paste.
function handleLargeInput(event) {
  if (!event.cancelable || event.isComposing) return;
  const pasted = event.clipboardData?.getData("text/plain") ?? event.data;
  if (!pasted || pasted.length < 8000) return;
  event.preventDefault();
  const before = input.selectionStart;
  const text = pasted.replace(/\r\n?/g, "\n");
  input.value =
    input.value.slice(0, before) + text + input.value.slice(input.selectionEnd);
  input.setSelectionRange(before + text.length, before + text.length);
  sync();
}
input.addEventListener("paste", handleLargeInput);
input.addEventListener("beforeinput", handleLargeInput);
