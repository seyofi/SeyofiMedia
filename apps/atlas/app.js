(() => {
  const { options, compose } = globalThis.KushAtlas;
  const form = document.querySelector("#composer");
  const output = document.querySelector("#prompt-output");

  for (const group of form.querySelectorAll("[data-group]")) {
    const name = group.dataset.group;

    for (const [index, option] of options[name].entries()) {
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
      text.textContent = option.label;
      label.append(input, text);
      group.append(label);
    }
  }

  function selection() {
    return Object.fromEntries(new FormData(form));
  }

  // Show only the views and camera moves that fit the chosen subject.
  function matchSubject(subject) {
    for (const input of form.querySelectorAll("input[data-subject]")) {
      input.parentElement.hidden = input.dataset.subject !== subject;
    }

    for (const name of ["pose", "shot"]) {
      if (form.querySelector(`input[name="${name}"]:checked`).dataset.subject !== subject) {
        form.querySelector(`input[name="${name}"][data-subject="${subject}"]`).checked = true;
      }
    }
  }

  function render() {
    matchSubject(selection().subject);
    const choice = selection();

    for (const field of form.querySelectorAll("[data-mode]")) {
      field.hidden = field.dataset.mode !== choice.mode;
    }

    form.querySelector("[data-setting]").hidden = choice.subject === "city";
    output.value = compose(choice).full;
  }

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
        button.textContent = "Copy failed, select the text";
        return;
      }
    }

    const label = button.textContent;
    button.textContent = "Copied";
    setTimeout(() => {
      button.textContent = label;
    }, 1500);
  }

  form.addEventListener("input", render);
  form.addEventListener("submit", (event) => event.preventDefault());
  render();

  document.addEventListener("click", (event) => {
    const button = event.target.closest("button[data-copy]");

    if (!button) {
      return;
    }

    const target = button.dataset.copy;
    const text =
      target === "negative"
        ? compose(selection()).negative
        : document.querySelector(target).value.trim();

    copy(text, button);
  });
})();
