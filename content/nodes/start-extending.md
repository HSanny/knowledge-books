---
id: start-extending
title: "How to Extend This Book"
type: guide
chapter: start
order: 4
summary: "The file layout and the four-step process for adding a node, an edge, or a whole chapter."
confidence: established
---

The rendered HTML is a build artifact. Never edit it — edit the content files and rebuild.

```
water-kb/
  content/
    book.yaml        chapter order, node types, relation types, confidence vocab
    sources.yaml     the citation registry
    edges.yaml       every typed link between nodes
    nodes/*.md       one file per node: YAML frontmatter + Markdown body
  build.py           reads content/, writes site/index.html
  site/index.html    the deliverable (self-contained, no network needed)
```

### Adding a node

1. Create `content/nodes/<id>.md`. The filename stem should equal the frontmatter `id`.
2. Fill the frontmatter. `id`, `title`, `type`, `chapter`, and `summary` are required; `type` and `chapter` must exist in `book.yaml`.
3. Write the body in Markdown. Link to other nodes with `[Label](#node-id)` — the build validates every one of these and fails loudly on a dead link.
4. Run `python3 build.py`.

### Adding an edge

Append to `content/edges.yaml`:

```yaml
- from: cause-pump-start
  to: sig-pressure-spike
  rel: causes
  confidence: established
  note: "Rapid rotor acceleration against a closed or slow-opening check valve."
  sources: [thingslog-transients]
```

`rel` must be one of the relations declared in `book.yaml`. Edges are the highest-value thing you can add: a node with no edges is a dead end in the graph, and the build reports orphans so you can find them.

### Adding a source

Append a key to `content/sources.yaml`, then cite it by that key from any node or edge. The build rejects citations to unknown keys.

### Conventions worth keeping

- **One claim, one confidence tag.** If a node mixes established physics with a shop-floor heuristic, say so inline rather than averaging the two into a misleading badge.
- **Numbers carry units and a source.** A range without a citation is a guess, and six months from now you will not remember which it was.
- **Causes list a fingerprint.** Every `cause` node should state what other parameters move, in what order, and over what timescale. That is what makes the graph usable for diagnosis rather than trivia.
- **Prefer adding edges to adding prose.** The graph gets more useful superlinearly in edge count.
