// Prompt Studio and copy buttons. The form names its atlas in data-atlas, and the page's
// lang attribute picks the chip labels (prompts stay in English: generators follow it best).
(() => {
  const { options, compose, fits } = globalThis.KushAtlas;
  const arabic = document.documentElement.lang.startsWith("ar");
  const words = arabic
    ? { copied: "تم النسخ", failed: "تعذّر النسخ، حدّد النص وانسخه" }
    : { copied: "Copied", failed: "Copy failed, select the text" };

  async function copy(text, button) {
    try {
      await navigator.clipboard.writeText(text);
    } catch {
      const helper = document.createElement("textarea");
      helper.value = text;
      document.body.append(helper);
      helper.select();
      const copied = document.execCommand("copy");
      helper.remove();

      if (!copied) {
        button.textContent = words.failed;
        return;
      }
    }

    const label = button.dataset.label ?? button.textContent;
    button.dataset.label = label;
    button.textContent = words.copied;
    setTimeout(() => {
      button.textContent = label;
    }, 1500);
  }

  function mountStudio(form) {
    const atlas = form.dataset.atlas;
    const groups = options(atlas);
    const output = document.querySelector(form.dataset.output);

    for (const group of form.querySelectorAll("[data-group]")) {
      const name = group.dataset.group;

      for (const [index, option] of groups[name].entries()) {
        const label = document.createElement("label");
        const input = Object.assign(document.createElement("input"), {
          type: "radio",
          name,
          value: option.id,
          checked: index === 0
        });

        if (option.subject) {
          input.dataset.subject = option.subject;
        }

        const text = document.createElement("span");
        text.textContent = arabic ? option.ar : option.en;
        label.append(input, text);
        group.append(label);
      }
    }

    const selection = () => Object.fromEntries(new FormData(form));

    // Show only the views and camera moves that fit the chosen subject.
    function matchSubject(subject) {
      for (const name of ["pose", "shot"]) {
        const inputs = [...form.querySelectorAll(`input[name="${name}"]`)];

        for (const input of inputs) {
          input.parentElement.hidden = !fits(input.dataset, subject);
        }

        const checked = inputs.find((input) => input.checked);

        if (!checked || !fits(checked.dataset, subject)) {
          inputs.find((input) => fits(input.dataset, subject)).checked = true;
        }
      }
    }

    function render() {
      matchSubject(selection().subject);
      const choice = selection();
      const subject = groups.subject.find((option) => option.id === choice.subject);

      for (const field of form.querySelectorAll("[data-mode]")) {
        field.hidden = field.dataset.mode !== choice.mode;
      }

      form.querySelector("[data-setting]").hidden = Boolean(subject.ownSetting);
      output.value = compose(atlas, choice).full;
    }

    form.addEventListener("input", render);
    form.addEventListener("submit", (event) => event.preventDefault());
    render();

    return () => compose(atlas, selection());
  }

  const studios = new Map();

  for (const form of document.querySelectorAll("form[data-atlas]")) {
    studios.set(form.id, mountStudio(form));
  }

  document.addEventListener("click", (event) => {
    const button = event.target.closest("button[data-copy]");

    if (!button) {
      return;
    }

    // data-copy is a textarea selector, or "negative:<form id>" for that studio's exclusions.
    const target = button.dataset.copy;
    const text = target.startsWith("negative:")
      ? studios.get(target.slice("negative:".length))().negative
      : document.querySelector(target).value.trim();

    copy(text, button);
  });
})();
