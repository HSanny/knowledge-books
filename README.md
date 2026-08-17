# Water Sensing: A Causal Knowledge Map

A linked, extensible knowledge book and graph covering water quality sensing —
parameters, sensors, signal signatures, and the real-world events behind them —
built for the question **"the number moved, why?"**

It builds two things from the same content: a **multi-page static website** ready for
GitHub Pages, with a clean URL per node, and a **single self-contained HTML file** you
can email to someone or read offline. Neither makes a network request.

---

## Quick start

```bash
pip install -r requirements.txt
python3 build.py
python3 -m http.server -d site 8000     # then open http://localhost:8000
```

Edit anything under `content/`, re-run `python3 build.py`, refresh the browser.

---

## What's in it

| Chapter | Nodes | What it covers |
|---|---|---|
| Orientation | 4 | How to read the book, the five-component signal decomposition, the causal stance |
| Water Contexts | 13 | Surface water, wastewater, aquaculture, and their sub-contexts |
| Parameters | 20 | DO, pH, EC, turbidity, ORP, pressure, nutrients, pigments, and more |
| Sensors | 13 | Measurement principle, drift behaviour, fouling sign, failure modes |
| Signal Signatures | 12 | Steps, spikes, transients, drift, sawtooth, flatline, hysteresis, clipping |
| Causes & Events | 20 | Each with a **multi-parameter fingerprint**: what moves, in what order, how fast |
| Pitfalls | 10 | The ways water data lies to models |
| Modeling & Prediction | 13 | Transforms, detection, validation, loss design |
| Data Sources | 10 | Open datasets, APIs, benchmarks, and a collection checklist |
| Standards & Thresholds | 7 | Regulatory anchors usable as labels and sanity bounds |

**122 nodes, 257 typed edges, 36 cited sources.**

**24 generated diagrams** are embedded where a shape is easier to see than to describe:
every signature node carries a plot of what that shape actually looks like, the major
causes carry multi-channel fingerprint panels, and the concept nodes carry schematics.
They are drawn by `figures.py` as inline SVG using CSS custom properties, so they follow
the light/dark theme and stay crisp at any size.

### The two spines

- **Book** — the study path. Sidebar tree, filter-as-you-type, prev/next, cross-linked prose.
- **Graph** — the lookup path. Force-directed, filterable by node type, click a node to
  open it, hover to isolate its neighbourhood.

Every node carries a **confidence badge**:

- `Established` — physical law, regulation, or well-replicated published result
- `Typical` — commonly reported range or behaviour; varies by site and instrument
- `Heuristic` — practitioner rule of thumb; a useful prior, not evidence

When fine-tuning a model against this book, treat `heuristic` and `typical` claims
as **hypotheses to test on your own data**, never as labels.

---

## Publishing it live (GitHub Pages)

The repo ships with a workflow at `.github/workflows/pages.yml` that rebuilds the
book and republishes it on every push to `main`.

**One-time setup:**

```bash
git remote add origin https://github.com/<you>/water-kb.git
git push -u origin main
```

Then in the repo on GitHub: **Settings → Pages → Build and deployment → Source:
GitHub Actions**. That's it. Within a minute or two the book is live at:

```
https://<you>.github.io/water-kb/
```

Every node is a real page, so links are clean and bookmarkable:

```
https://<you>.github.io/water-kb/sig-pressure-transient/
https://<you>.github.io/water-kb/chapter/signatures/
https://<you>.github.io/water-kb/graph/
https://<you>.github.io/water-kb/offline/water-handbook.html
```

**After that, the loop is:** edit a file under `content/` (locally, or directly in
GitHub's web editor), commit, push. The Action runs `build.py --strict`, which
validates every internal link, citation, and edge endpoint. If you typo a node id,
**the build fails and the live site keeps the last good version** — you get a red
check instead of a broken page.

You never edit anything under `site/` by hand — the build wipes and regenerates it.

### Alternatives

- **No Actions.** Commit `site/` and set Pages source to "Deploy from a branch →
  main → /docs" (rename `site` to `docs` first). You then rebuild and commit manually.
- **Private repo.** Pages needs a paid plan for private repos. Otherwise drag the
  `site/` folder onto [Netlify Drop](https://app.netlify.com/drop).
- **Just send it to someone.** Email `site/offline/water-handbook.html`. One file,
  whole book, works with no network.

---

## Project layout

```
water-kb/
├── build.py            # reads content/ + figures.py, writes the whole site/
├── figures.py          # SVG figure generation (deterministic, theme-aware)
├── requirements.txt
├── assets/             # style.css, app.js, favicon.svg — copied into site/
├── content/
│   ├── book.yaml       # chapter order, node types, relation types, confidence vocab
│   ├── sources.yaml    # the citation registry
│   ├── edges.yaml      # every typed link between nodes  ← the graph
│   └── nodes/*.md      # one file per node: YAML frontmatter + Markdown body
└── site/               # BUILD OUTPUT — never edit by hand, it is wiped each build
    ├── index.html                      home page with chapter cards
    ├── chapter/<chapter-id>/           chapter landing pages
    ├── <node-id>/                      one page per node, clean shareable URL
    ├── graph/                          full-page interactive graph explorer
    ├── offline/water-handbook.html     the whole book as one self-contained file
    └── assets/
```

---

## Extending it

### Add a node

Create `content/nodes/<id>.md` where the filename stem equals the frontmatter `id`:

```markdown
---
id: cause-ice-cover
title: "Ice Cover and Under-Ice Conditions"
type: cause
chapter: causes
order: 21
summary: "One line describing what this node is about."
confidence: typical
sources: [usgs-tm1d3]
---

Body in Markdown. Link to other nodes with [Label](#node-id) —
the build validates every internal link and fails loudly on a dead one.
```

`type` and `chapter` must already exist in `book.yaml`. Every id in `sources`
must exist in `sources.yaml`.

### Add an edge

Edges are the highest-value thing you can add — the graph gets more useful
superlinearly in edge count. Append to `content/edges.yaml`:

```yaml
- from: cause-ice-cover
  to: sig-flatline
  rel: causes
  confidence: typical
  note: "A frozen sensor reports a plausible constant and passes every range check."
  sources: [usgs-tm1d3]
```

`rel` must be one of the relations declared in `book.yaml`. Available relations:
`measured_by`, `causes`, `indicates`, `correlates_with`, `confounds`, `precedes`,
`applies_to`, `constrains`, `detected_by`, `see_also`. Each has a declared inverse,
so a single edge shows up correctly phrased on **both** nodes.

### Add a figure

Write a function in `figures.py` returning an SVG string, register it in the `FIGURES`
dict, then reference it from any node body:

````markdown
```figure
name: sig-step
caption: What a step change looks like, and what it does not.
```
````

The `Fig` helper gives you normalised coordinates (`t` and `v` both 0–1), seeded noise,
stacked panels, reference lines, and annotations, so a new plot is usually ten lines.
Never hard-code a colour — use the `s1`–`s5`, `warn`, and `ref` classes so the figure
follows the theme. Randomness is seeded, so builds stay byte-identical and diffs stay clean.

### Add a source

Append a key to `content/sources.yaml`, then cite it from any node or edge.

### Add a chapter or node type

Append to `book.yaml` under `chapters` or `types` (with a colour), then start
using the new id.

---

## Build validation

`build.py` fails the build on:

- missing or malformed frontmatter, or an `id` that doesn't match the filename
- unknown `type`, `chapter`, or `confidence` value
- a citation to a source key that isn't in `sources.yaml`
- a dead internal link — `[x](#does-not-exist)`
- an edge referencing a nonexistent node, or an undeclared relation
- a `​```figure` block naming a figure that isn't registered

and warns (non-fatally) on:

- orphan nodes with no edges
- sources declared but never cited

Run `python3 build.py --strict` to make warnings fatal too — useful in CI.

---

## Conventions worth keeping

- **One claim, one confidence tag.** If a node mixes established physics with a
  shop-floor heuristic, say so inline rather than averaging the two.
- **Numbers carry units and a source.** A range without a citation is a guess, and
  in six months you won't remember which it was.
- **Causes list a fingerprint.** Every `cause` node should state what other
  parameters move, in what order, over what timescale. That's what makes the graph
  usable for diagnosis rather than trivia.
- **Prefer adding edges to adding prose.**

---

## Scope and caveats

Coverage is centred on **surface water, wastewater/industrial effluent, and
aquaculture**, with distribution networks included as an adjacent context because
that's where the pressure-signature literature lives.

Regulatory figures are orientation only, current as of writing, and are not a
compliance reference — verify against the current rule text before relying on them.
Threshold values (DO minima, ORP bands, turbidity limits) are starting priors that
should be re-established from your own data; several nodes say exactly how.
