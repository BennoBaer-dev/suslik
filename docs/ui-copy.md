# UI copy and terminology

Short reference for button labels, page headings and accessible names.

## Terminology glossary
- Face library: learned people and their reference images (`/gesichter`).
- Run a session: guided learning run (`/lernlauf`).
- Review clusters: anchor review (`/lernlauf/anker`).
- Body names: named persons (`/koerpernamen`).
- Vision checks: vision detection (`/vision`).
- Watcher setup / Watcher findings: live watcher pages (`/live`, `/live_alerts`).
- Walk-throughs: daily pass view (`/durchgaenge`).
- Camera events: event list (`/ereignisse`).
- Presence timeline: presence view (`/anwesenheit`).
- Frigate connection: Frigate page (`/frigate`).
- Hardware & load: system stats (`/systemstat`).

## Button-label rules
- Short, imperative, no first-person ("my"), no ellipses, no exclamation marks, no ALL-CAPS words.
- Maximum 32 characters unless the label contains a `{placeholder}` or is in the documented exception list.
- Prefer the existing house vocabulary; reuse existing keys with placeholders.

## Visible label vs. accessible name
- Visible labels stay short. When a per-item control's visible label no longer names its
  object (person, camera, photo), add a specific `title`/`aria-label` using the object
  already available in the route. Reuse existing keys with placeholders; add new keys
  only when necessary and translate them in all six locales.

## Running the copy/i18n tests
```
python3 -m unittest discover -s tests -v
```
