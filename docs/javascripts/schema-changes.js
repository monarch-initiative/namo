// Renders docs/schema-changes.md from the JSON that `just schema-changes-page`
// embeds in it. PROTOTYPE (namo#108).
(function () {
  const REPO = "https://github.com/monarch-initiative/namo";
  const KINDS = [
    ["removed", "Removed", "Records using these stop validating"],
    ["changed", "Changed", "Range, cardinality, mapping or meaning changed"],
    ["added", "Added", "Nothing to do unless you want them"],
  ];
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);

  function start() {
    const root = document.getElementById("namo-changes");
    const src = document.getElementById("namo-changes-data");
    if (!root || !src) return;
    const data = JSON.parse(src.textContent);
    const order = data.commits.map((c) => c.commit);
    const pos = (sha) => order.indexOf(sha);
    // Entries carry their pull request's merge commit; a pull request that
    // changed nothing in the schema is not in the commit list, so place each
    // entry by the commit list.
    const options = data.commits.map((c) => `<option value="${esc(c.commit)}">${esc(c.label)}</option>`).join("");
    root.innerHTML = `
      <div class="nc-bar">
        <div class="nc-row">
          <label>My records validate at <select id="nc-from">${options}</select></label>
          <label>Moving to <select id="nc-to">${options}</select></label>
        </div>
        <div class="nc-row">
          <label>Find an element <input type="search" id="nc-q" placeholder="cell_source, Protocol…" autocomplete="off"></label>
          <label class="nc-check"><input type="checkbox" id="nc-mig"> Only changes that need action</label>
        </div>
      </div>
      <div id="nc-summary" class="nc-summary" aria-live="polite"></div>
      <div id="nc-list"></div>`;
    const from = root.querySelector("#nc-from"), to = root.querySelector("#nc-to");
    const q = root.querySelector("#nc-q"), mig = root.querySelector("#nc-mig");
    from.value = order[0];
    to.value = order[order.length - 1];

    const needsAction = (e) => e.kind === "removed" || !!e.migration || e.narrows;

    function render() {
      const a = pos(from.value), b = pos(to.value);
      const summary = root.querySelector("#nc-summary"), list = root.querySelector("#nc-list");
      if (b <= a) {
        summary.innerHTML = `<p>Choose a later commit under “Moving to” than under “My records validate at”.</p>`;
        list.innerHTML = "";
        return;
      }
      const inRange = data.entries.filter((e) => { const i = pos(e.commit); return i > a && i <= b; });
      const term = q.value.trim().toLowerCase();
      const shown = inRange.filter((e) => (!mig.checked || needsAction(e)) &&
        (!term || e.elements.some((el) => el.toLowerCase().includes(term))));
      const count = (k) => inRange.filter((e) => e.kind === k).length;
      const todo = inRange.filter((e) => e.migration || (e.narrows && !e.migration) || (e.kind === "removed" && !e.migration));
      summary.innerHTML = `
        <p class="nc-counts">${KINDS.map(([k, l]) => `<a class="nc-k nc-${k}" href="#nc-g-${k}">${count(k)} ${l.toLowerCase()}</a>`).join(" ")}</p>` +
        (todo.length ? `<p><strong>Before your records validate at <code>${esc(to.value)}</code>:</strong></p>
          <ol class="nc-todo">${todo.map((e) => `<li>${e.elements.slice(0, 3).map((x) => `<code>${esc(x)}</code>`).join(" ")}${e.elements.length > 3 ? " …" : ""}: ${esc(e.migration || "This definition now covers less; check records typed against it. No migration is written yet.")}</li>`).join("")}</ol>`
          : `<p>No change in this range asks records to change.</p>`);
      list.innerHTML = KINDS.map(([k, label, note]) => {
        const es = shown.filter((e) => e.kind === k);
        if (!es.length) return "";
        return `<section class="nc-group nc-${k}" id="nc-g-${k}">
          <h2>${label} <span class="nc-n">${es.length}</span></h2><p class="nc-note">${note}</p>
          ${es.map((e) => `<article class="nc-entry">
            <div class="nc-els">${e.elements.map((x) => `<code>${esc(x)}</code>`).join(" ")}${e.narrows ? ` <span class="nc-flag">narrows</span>` : ""}${e.noted ? "" : ` <span class="nc-flag nc-flag-plain">no note</span>`}</div>
            <p class="nc-sum">${esc(e.summary)}</p>
            ${e.reason ? `<p>${esc(e.reason)}</p>` : ""}
            ${e.migration ? `<div class="nc-mig"><strong>Migration</strong><br>${esc(e.migration)}</div>` : ""}
            ${e.diff.length ? `<details class="nc-diff"><summary>What the schema diff shows</summary><ul>${e.diff.map((d) => `<li>${esc(d)}</li>`).join("")}</ul></details>` : ""}
            <p class="nc-prov">${esc(e.date)} · <a href="${REPO}/pull/${e.pr}">#${e.pr}</a> ${esc(e.title)}${e.issues.map((i) => ` · <a href="${REPO}/issues/${i}">issue #${i}</a>`).join("")} · <code>${esc(e.commit)}</code></p>
          </article>`).join("")}
        </section>`;
      }).join("") || `<p>No element in this range matches.</p>`;
    }
    [from, to, mig].forEach((el) => el.addEventListener("change", render));
    q.addEventListener("input", render);
    render();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
