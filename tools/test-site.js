// Checks every generated page: each studio builds, every subject, mode and visible option
// composes without error, copy buttons point at something, ids are unique and local links resolve.
// Needs jsdom:  npm install jsdom   then   node tools/test-site.js
const { JSDOM } = require("jsdom");
const fs = require("fs");
const path = require("path");

const root = path.resolve(__dirname, "..");
const pages = ["index", "kerma", "napata", "meroe", "nubia", "funj", "library", ...fs.readdirSync(root).filter((f) => /^read-.*\.html$/.test(f)).map((f) => f.slice(0, -5))].flatMap((p) => [`${p}.html`, `ar/${p}.html`]);
let failures = 0;
const fail = (page, message) => {
  failures += 1;
  console.error(`FAIL ${page}: ${message}`);
};

for (const page of pages) {
  const file = path.join(root, page);
  const html = fs.readFileSync(file, "utf8");
  const scripts = [...html.matchAll(/<script src="([^"]+)"><\/script>/g)].map((m) => m[1]);
  const dom = new JSDOM(html.replace(/<script src="[^"]+"><\/script>/g, ""), { runScripts: "outside-only", url: "https://example.test/" + page });
  const w = dom.window;
  const doc = w.document;

  try {
    for (const src of scripts) {
      w.eval(fs.readFileSync(path.join(path.dirname(file), src.split("?")[0]), "utf8"));
    }
  } catch (error) {
    fail(page, `script error ${error.message}`);
    continue;
  }

  const ids = [...doc.querySelectorAll("[id]")].map((e) => e.id);
  const dupes = ids.filter((id, i) => ids.indexOf(id) !== i);
  if (dupes.length) fail(page, `duplicate ids ${dupes}`);

  for (const a of doc.querySelectorAll("a[href]")) {
    const href = a.getAttribute("href");
    if (/^(https?:|mailto:)/.test(href)) continue;
    const [target, hash] = href.split("#");
    const targetFile = target ? path.join(path.dirname(file), target) : file;
    if (!fs.existsSync(targetFile)) {
      fail(page, `missing file ${href}`);
      continue;
    }
    if (hash) {
      const other = target ? new JSDOM(fs.readFileSync(targetFile, "utf8")).window.document : doc;
      if (!other.getElementById(hash)) fail(page, `missing anchor ${href}`);
    }
  }

  for (const img of doc.querySelectorAll("img[src]")) {
    const src = img.getAttribute("src");
    if (!/^https?:/.test(src) && !fs.existsSync(path.join(path.dirname(file), src))) fail(page, `missing image ${src}`);
  }

  for (const button of doc.querySelectorAll("button[data-copy]")) {
    const target = button.dataset.copy;
    if (target.startsWith("negative:")) {
      if (!doc.getElementById(target.slice(9))) fail(page, `copy target ${target}`);
    } else if (!doc.querySelector(target)) {
      fail(page, `copy target ${target}`);
    }
  }

  let checked = 0;
  for (const form of doc.querySelectorAll("form[data-atlas]")) {
    const output = doc.querySelector(form.dataset.output);
    const radios = (name) => [...form.querySelectorAll(`input[name="${name}"]`)];
    const fire = () => form.dispatchEvent(new w.Event("input", { bubbles: true }));
    const arabic = doc.documentElement.lang === "ar";
    const firstChip = form.querySelector('[data-group="subject"] span').textContent;
    if (arabic && !/[\u0600-\u06FF]/.test(firstChip)) fail(page, "chip labels are not Arabic");

    for (const subject of radios("subject")) {
      subject.checked = true;
      fire();
      for (const mode of radios("mode")) {
        mode.checked = true;
        fire();
        const group = mode.value === "video" ? "shot" : "pose";
        const visible = radios(group).filter((r) => !r.parentElement.hidden);
        if (!visible.length) fail(page, `${subject.value} has no ${group}`);
        for (const view of visible) {
          for (const setting of radios("setting")) {
            view.checked = true;
            setting.checked = true;
            fire();
            if (!output.value.includes("Avoid:")) fail(page, `empty prompt ${subject.value} ${view.value}`);
            if (/undefined/.test(output.value)) fail(page, `undefined in prompt ${subject.value} ${view.value}`);
            checked += 1;
          }
        }
      }
    }
  }
  console.log(`ok ${page}${checked ? ` (${checked} prompts)` : ""}`);
}

process.exit(failures ? 1 : 0);
