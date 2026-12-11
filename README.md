# playguardpros.com: Bluebonnet PlayGuard website

Static site served free by GitHub Pages from the root of this repository. Every page is plain HTML, so search engines and AI search tools can read it without running JavaScript.

## Folders
| Path | What it is |
|---|---|
| `_src/` | The source. `config.json` (phone, email, address, hours, form service, analytics), page wording in `content_*.py`, design in `static/site.css`, motion and forms in `static/site.js`. GitHub Pages does not publish folders that start with `_`. |
| `assets/` | Logo, photos (`assets/work/`), fonts, CSS and JS. Photo paths used by ads must not be renamed. |
| everything else | The built website. Don't edit these files by hand; rebuild instead. |

## Change something
1. Edit `_src/config.json` for business details, or the `_src/content_*.py` file for page wording.
2. From the `_src` folder run `python build.py` (Windows: `py build.py`). Needs Python 3.8+ only.
3. Commit and push. GitHub Pages updates in a minute or two.

## Add project photos
Put the photo in `assets/work/` as `name-640.jpg`, `name-1320.jpg` (and `.webp` versions if you can), then add a figure to `projects()` in `_src/content_more.py` and rebuild.

## Roll back
The site before the December 2026 redesign is saved on branch `backup/pre-redesign-2026-12-10`. To restore it: on GitHub, compare that branch to `main`, or locally run `git checkout backup/pre-redesign-2026-12-10 -- .` then commit and push.
