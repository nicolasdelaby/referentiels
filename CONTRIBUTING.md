# Contributing

Issues and pull requests are welcome: a bug in `ref.py`, a pitfall for a guide, a better description or a
missing metric in a framework written in our own words (ITIL 2011), a new framework whose licence allows
it. `CLAUDE.md` holds the maintenance rules; this file says what every contribution must respect.

## Every contribution

- **Sign off your commits** (`git commit -s`): it adds a `Signed-off-by:` line certifying, under the
  [Developer Certificate of Origin](https://developercertificate.org/), that you wrote the change or have
  the right to submit it. Pull requests without it are not merged. This is what lets anyone trace where
  every line comes from.
- **Run the tests**: `python3 -m unittest discover tests` (standard Python, nothing to install).
- **Nothing specific to an organisation**: no client, person, company process or private path. Examples
  are fictional businesses only.
- **Generated files are never edited by hand** (`elements.csv`, `metrics.csv`, `details.csv`,
  `version.json`, `md/`, `NOTICE.md` in a version folder, `FRAMEWORKS.md`, `framework.json`): change the
  source or `ref.py`, then regenerate.
- English, as the rest of the repository.

## Improving a framework written in our own words (ITIL 2011)

The source is `axelos/itil/v2011/source/`: `itil2011-elements.csv` (one line per stage, process or
function) and `itil2011-metrics.csv`. Edit them, then:

```bash
python3 ref.py import axelos/itil/v2011/source/source.json    # checks the source, regenerates everything
python3 -m unittest discover tests
```

**Write in your own words — this is what keeps the repository publishable.**

- **Copyright protects wording, not ideas.** Facts ("Incident Management restores service"), the names of
  the processes and the trade's standard terms are free: *confidentiality, integrity, availability*,
  *fit for purpose / fit for use*, *single point of contact*, *MTTR*, *CMDB*, *SLA*, *known error*.
- **Never copy or translate a sentence** from the ITIL books, a training course or a website, and do not
  rephrase one sentence by sentence with it open beside you. Write from what you know, short and plain.
- **Never import someone else's breakdown.** Sub-processes, RACI tables and process lists published by
  consultancies are their own work (and are not ITIL 2011 — see the guide).
- **Check before proposing**: save the pages you know cover the same ground as `.txt`, `.md` or `.html`
  in a folder **outside the repository**, then

  ```bash
  python3 ref.py overlap ~/somewhere/their-pages --ref axelos/itil      # 6 words by default; --n 5 is stricter
  ```

  Any shared sequence of 6 words must be rewritten, unless it is only standard terms. Never commit those
  pages.
- **IDs never change.** A new element gets a new ID; an ID is never renamed or reused.

## A new framework

Check its licence **first**, then follow "New framework from another publisher" in `CLAUDE.md`. Open an
issue before the work if in doubt.
