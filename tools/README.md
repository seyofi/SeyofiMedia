# Kush Atlas site

The pages are generated. Edit `tools/build.py` (page text, English and Arabic) or `js/data/*.js`
(Prompt Studio options), then run:

    python3 tools/build.py      # writes index, kerma, napata, meroe, heroes and ar/ copies
    npm install jsdom && node tools/test-site.js   # checks every studio, prompt, link and copy button

- `js/atlas.js` is the prompt engine, `js/studio.js` builds the chips and copy buttons.
- Arabic pages live in `ar/`, right to left, set in Cairo. Prompts stay in English on purpose.
- Napata, Meroe and the series page use drawn SVG scenes, labelled as illustrations. Replace them
  with generated pictures only after checking each against the sources on the page.
