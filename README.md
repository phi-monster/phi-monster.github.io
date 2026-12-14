# Φ the monster

*Said aloud: "fight the monster."*

> *physical AI fight the monster.*

Source of <https://φ.monster>.

Everything published is in `site/`: plain static files, no build step. Pushing to `main` publishes it through GitHub Pages.

- `site/index.html` — the official page, <https://φ.monster/>
- `site/bodybrain/index.html` — the Body Brain waiting page with the launch list, <https://φ.monster/bodybrain/>

Both pages are single files: hand-written WebGL2, no libraries, no fonts or scripts loaded from elsewhere.

Chinese pages: `site/zh/index.html` and `site/zh/bodybrain/index.html` are built from the English pages by `python3 tools/zh.py` (run it after any change to an English page; it stops if a translated string no longer matches). A language switch sits at the top right of all four pages.
