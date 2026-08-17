#!/usr/bin/env python3
"""
Build the Water Sensing handbook.

Reads content/ and writes two things into site/:

  1. A multi-page static website, ready for GitHub Pages:
         site/index.html                 home
         site/chapter/<chapter-id>/      chapter landing pages
         site/<node-id>/                 one page per node, clean shareable URL
         site/graph/                     full-page graph explorer
         site/assets/                    shared css + js
  2. site/offline/water-handbook.html    the whole book as one self-contained file

Neither output makes a network request or uses browser storage, so both work
from file:// as well as over http.

Usage:
    python3 build.py
    python3 build.py --strict     # also fail on warnings

Requires: pyyaml, markdown   ->  pip install -r requirements.txt
"""

import argparse
import html
import json
import pathlib
import re
import shutil
import urllib.parse
import sys

try:
    import yaml
except ImportError:
    sys.exit("Missing dependency: pip install pyyaml")
try:
    import markdown
except ImportError:
    sys.exit("Missing dependency: pip install markdown")

import figures

ROOT = pathlib.Path(__file__).resolve().parent
CONTENT = ROOT / "content"
NODES_DIR = CONTENT / "nodes"
ASSETS_SRC = ROOT / "assets"
SITE = ROOT / "site"

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n(.*)$", re.S)
FIGURE_RE = re.compile(r"^```figure\s*\n(.*?)\n```\s*$", re.M | re.S)
LINK_RE = re.compile(r'href="#([a-z0-9\-]+)"')

errors: list[str] = []
warnings: list[str] = []
err = errors.append
warn = warnings.append


# --------------------------------------------------------------------------- load

def load_yaml(path: pathlib.Path):
    if not path.exists():
        sys.exit(f"Missing required file: {path}")
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def load_nodes() -> list[dict]:
    nodes = []
    for path in sorted(NODES_DIR.glob("*.md")):
        m = FRONTMATTER_RE.match(path.read_text(encoding="utf-8"))
        if not m:
            err(f"{path.name}: missing or malformed YAML frontmatter")
            continue
        try:
            meta = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError as exc:
            err(f"{path.name}: frontmatter is not valid YAML -- {exc}")
            continue
        meta["_md"] = m.group(2)
        meta["_file"] = path.name
        for field in ("id", "title", "type", "chapter", "summary"):
            if not meta.get(field):
                err(f"{path.name}: required frontmatter field '{field}' is missing")
        if meta.get("id") and meta["id"] != path.stem:
            err(f"{path.name}: frontmatter id '{meta['id']}' does not match filename stem")
        nodes.append(meta)
    return nodes


# --------------------------------------------------------------------------- render

def render_markdown(text: str, node_id: str) -> str:
    """Convert Markdown, resolving ```figure blocks into <figure> elements."""
    blocks: list[str] = []

    def grab(m):
        spec = {}
        for ln in m.group(1).split("\n"):
            if ":" in ln:
                k, v = ln.split(":", 1)
                spec[k.strip()] = v.strip()
        name = spec.get("name", "")
        if name not in figures.FIGURES:
            err(f"{node_id}: unknown figure '{name}' (add it to figures.FIGURES)")
            return ""
        cap = spec.get("caption", "")
        svg = figures.render(name)
        cap_html = f"<figcaption>{html.escape(cap)}</figcaption>" if cap else ""
        blocks.append(f'<figure class="figbox">{svg}{cap_html}</figure>')
        return f"\n\nFIGBLOCK{len(blocks) - 1}ENDFIG\n\n"

    text = FIGURE_RE.sub(grab, text)
    md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "attr_list"],
                           output_format="html5")
    out = md.convert(text)
    for i, blk in enumerate(blocks):
        out = out.replace(f"<p>FIGBLOCK{i}ENDFIG</p>", blk).replace(f"FIGBLOCK{i}ENDFIG", blk)
    return out


def build_model(book, sources, edges, nodes):
    chapters = book.get("chapters", [])
    types = book.get("types", {})
    relations = book.get("relations", {})
    confidence = book.get("confidence", {})
    chapter_ids = {c["id"] for c in chapters}
    node_ids = {n["id"] for n in nodes if n.get("id")}
    source_ids = set(sources or {})

    for n in nodes:
        nid = n.get("id", n.get("_file"))
        if n.get("type") and n["type"] not in types:
            err(f"{nid}: unknown type '{n['type']}'")
        if n.get("chapter") and n["chapter"] not in chapter_ids:
            err(f"{nid}: unknown chapter '{n['chapter']}'")
        if n.get("confidence") and n["confidence"] not in confidence:
            err(f"{nid}: unknown confidence '{n['confidence']}'")
        for s in n.get("sources") or []:
            if s not in source_ids:
                err(f"{nid}: cites unknown source '{s}'")

    for n in nodes:
        body = render_markdown(n.pop("_md"), n.get("id", "?"))
        for target in LINK_RE.findall(body):
            if target in node_ids:
                continue
            if target.startswith("chapter-") and target[len("chapter-"):] in chapter_ids:
                continue
            err(f"{n.get('id')}: dead internal link to '#{target}'")
        n["body"] = body

    clean, degree = [], {nid: 0 for nid in node_ids}
    for i, e in enumerate(edges or []):
        where = f"edges.yaml entry {i + 1}"
        f, t, r = e.get("from"), e.get("to"), e.get("rel")
        if f not in node_ids or t not in node_ids:
            err(f"{where}: references unknown node ({f} -> {t})")
            continue
        if r not in relations:
            err(f"{where}: unknown relation '{r}'")
            continue
        for s in e.get("sources") or []:
            if s not in source_ids:
                err(f"{where}: cites unknown source '{s}'")
        clean.append({"f": f, "t": t, "r": r, "c": e.get("confidence", "typical"),
                      "n": e.get("note", ""), "s": e.get("sources") or []})
        degree[f] += 1
        degree[t] += 1

    for nid, d in sorted(degree.items()):
        if d == 0:
            warn(f"orphan node (no edges): {nid}")
    used = set()
    for n in nodes:
        used.update(n.get("sources") or [])
    for e in clean:
        used.update(e["s"])
    for s in sorted(source_ids - used):
        warn(f"source declared but never cited: {s}")

    order = {c["id"]: i for i, c in enumerate(chapters)}
    nodes.sort(key=lambda n: (order.get(n.get("chapter"), 999),
                              n.get("order", 999), n.get("title", "")))
    for n in nodes:
        n["deg"] = degree.get(n["id"], 0)

    adj: dict[str, list[dict]] = {n["id"]: [] for n in nodes}
    for e in clean:
        rel = relations[e["r"]]
        adj[e["f"]].append({"id": e["t"], "label": rel.get("label", e["r"]), "note": e["n"]})
        adj[e["t"]].append({"id": e["f"], "label": rel.get("inverse", e["r"]), "note": e["n"]})

    return {"book": book, "chapters": chapters, "types": types, "relations": relations,
            "confidence": confidence, "sources": sources or {}, "nodes": nodes,
            "edges": clean, "adj": adj}


# --------------------------------------------------------------------------- html helpers

E = html.escape


def rewrite_links(body: str, base: str) -> str:
    """Turn #node-id anchors into real relative page URLs."""
    def sub(m):
        t = m.group(1)
        if t.startswith("chapter-"):
            return f'href="{base}chapter/{t[len("chapter-"):]}/"'
        return f'href="{base}{t}/"'
    return LINK_RE.sub(sub, body)


def type_badge(M, t):
    ty = M["types"].get(t, {"label": t, "color": "#888"})
    return f'<span class="badge type" style="background:{ty["color"]}">{E(ty["label"])}</span>'


def sidebar(M, base, active=None):
    out = ['<aside id="sidebar"><div class="brand">',
           f'<a href="{base}index.html"><h1>{E(M["book"].get("title",""))}</h1></a>',
           f'<p>{E(M["book"].get("subtitle",""))}</p></div>',
           '<div class="searchwrap">',
           '<input id="search" type="search" placeholder="Filter nodes&nbsp;&nbsp;(press /)" '
           'autocomplete="off"></div><nav id="tree">']
    for ch in M["chapters"]:
        ns = [n for n in M["nodes"] if n["chapter"] == ch["id"]]
        if not ns:
            continue
        is_open = active in [n["id"] for n in ns] or active == ch["id"]
        out.append(f'<details class="chap"{" open" if is_open else ""}>'
                   f'<summary><span class="dot" style="background:{ch.get("color","#888")}">'
                   f'</span>{E(ch["title"])}<span class="cnt">{len(ns)}</span></summary><ul>')
        for n in ns:
            on = " on" if n["id"] == active else ""
            out.append(f'<li><a class="nav{on}" href="{base}{n["id"]}/" '
                       f'data-t="{E(n["title"].lower())}" '
                       f'data-s="{E(n["summary"].lower())}">{E(n["title"])}</a></li>')
        out.append("</ul></details>")
    out.append('<p class="nores" id="nores" style="display:none">No matches.</p>')
    out.append("</nav></aside>")
    return "".join(out)


def toolbar(M, base, crumb="", graph_on=False):
    return (f'<div id="bar"><button class="tbtn" id="menub">Menu</button>'
            f'<a class="tbtn" href="{base}index.html">Home</a>'
            f'<a class="tbtn{" on" if graph_on else ""}" href="{base}graph/">Graph</a>'
            f'<span class="spacer"></span><span class="crumb">{E(crumb)}</span>'
            f'<button class="tbtn" id="themeb">Dark</button></div>')


def page(M, base, title, desc, body, active=None, crumb="", graph_on=False, extra_head=""):
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc[:180])}">
<link rel="stylesheet" href="{base}assets/style.css">
<link rel="icon" href="{base}assets/favicon.svg" type="image/svg+xml">
{extra_head}
</head>
<body>
<div id="app">{sidebar(M, base, active)}<div id="main">{toolbar(M, base, crumb, graph_on)}
{body}
</div></div>
<script src="{base}assets/app.js"></script>
</body>
</html>
"""


def connections_html(M, nid, base):
    links = M["adj"].get(nid, [])
    if not links:
        return ""
    groups: dict[str, list] = {}
    for l in links:
        groups.setdefault(l["label"], []).append(l)
    by_id = {n["id"]: n for n in M["nodes"]}
    out = ['<div class="section"><h2>Connections</h2>']
    for label in sorted(groups):
        out.append(f'<div class="relgrp"><div class="rellabel">{E(label)}</div>')
        for l in groups[label]:
            t = by_id.get(l["id"])
            if not t:
                continue
            note = f'<span class="cn">{E(l["note"])}</span>' if l["note"] else ""
            out.append(f'<a class="conn" href="{base}{t["id"]}/"><span class="ct">'
                       f'{type_badge(M, t["type"])}{E(t["title"])}</span>{note}</a>')
        out.append("</div>")
    out.append("</div>")
    return "".join(out)


def sources_html(M, n):
    ids = list(n.get("sources") or [])
    for e in M["edges"]:
        if e["f"] == n["id"] or e["t"] == n["id"]:
            for s in e["s"]:
                if s not in ids:
                    ids.append(s)
    if not ids:
        return ""
    out = ['<div class="section"><h2>Sources</h2><ul class="srcs">']
    for sid in ids:
        s = M["sources"].get(sid)
        if not s:
            continue
        title = (f'<a href="{E(s["url"])}" target="_blank" rel="noopener">{E(s["title"])}</a>'
                 if s.get("url") else E(s["title"]))
        pub = E(s.get("publisher", "")) + (f', {s["year"]}' if s.get("year") else "")
        out.append(f'<li>{title}<div class="pub">{pub}</div></li>')
    out.append("</ul></div>")
    return "".join(out)


def node_article(M, n, base, prev, nxt):
    ch = next((c for c in M["chapters"] if c["id"] == n["chapter"]), {})
    cf = M["confidence"].get(n["confidence"], {"label": n["confidence"], "note": ""})
    deg = n["deg"]
    out = [f'<article><div class="badges">{type_badge(M, n["type"])}',
           f'<a class="badge" href="{base}chapter/{n["chapter"]}/">{E(ch.get("title", ""))}</a>',
           f'<span class="badge conf-{E(n["confidence"])}" title="{E(cf["note"])}">'
           f'{E(cf["label"])}</span>',
           f'<span class="badge">{deg} link{"" if deg == 1 else "s"}</span></div>',
           f"<h1>{E(n['title'])}</h1>",
           f'<p class="lede">{E(n["summary"])}</p>',
           rewrite_links(n["body"], base),
           connections_html(M, n["id"], base),
           sources_html(M, n)]
    if prev or nxt:
        out.append('<nav class="pager">')
        if prev:
            out.append(f'<a href="{base}{prev["id"]}/"><span class="dir">Previous</span>'
                       f'{E(prev["title"])}</a>')
        if nxt:
            out.append(f'<a class="nx" href="{base}{nxt["id"]}/"><span class="dir">Next</span>'
                       f'{E(nxt["title"])}</a>')
        out.append("</nav>")
    out.append("</article>")
    return "".join(out)


# --------------------------------------------------------------------------- site

def graph_payload(M):
    return {
        "types": M["types"],
        "nodes": [{"id": n["id"], "title": n["title"], "type": n["type"],
                   "summary": n["summary"], "deg": n["deg"]} for n in M["nodes"]],
        "edges": [{"f": e["f"], "t": e["t"]} for e in M["edges"]],
    }


def write(path: pathlib.Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def build_site(M):
    if SITE.exists():
        shutil.rmtree(SITE)
    SITE.mkdir(parents=True)
    (SITE / ".nojekyll").write_text("")
    shutil.copytree(ASSETS_SRC, SITE / "assets")

    nodes = M["nodes"]
    title = M["book"].get("title", "Handbook")
    sub = M["book"].get("subtitle", "")

    # ---- home
    n_src = len(M["sources"])
    cards = []
    for ch in M["chapters"]:
        ns = [n for n in nodes if n["chapter"] == ch["id"]]
        if not ns:
            continue
        cards.append(
            f'<a class="card" href="chapter/{ch["id"]}/">'
            f'<div class="op">{figures.opener(ch["id"], ch.get("color", "#888"))}</div>'
            f'<div class="body"><h3><span class="dot" style="background:{ch.get("color")}">'
            f'</span>{E(ch["title"])}<span class="n">{len(ns)}</span></h3>'
            f'<p>{E(ch.get("blurb", ""))}</p></div></a>')
    first = nodes[0]["id"] if nodes else "index.html"
    home = f"""<div class="hero">
<h1>{E(title)}</h1>
<p class="sub">{E(sub)}</p>
<div class="stats">
<div class="stat"><b>{len(nodes)}</b><span>nodes</span></div>
<div class="stat"><b>{len(M["edges"])}</b><span>typed links</span></div>
<div class="stat"><b>{len(M["chapters"])}</b><span>chapters</span></div>
<div class="stat"><b>{n_src}</b><span>cited sources</span></div>
</div></div>
<div class="callout"><div class="inner">
<p><b>This handbook is organised around one question: the number moved — why?</b></p>
<p>Most water-quality references are indexed by parameter. That is fine for study and
useless at 03:00 when turbidity jumped 40&nbsp;NTU and you need to know whether that is a
storm, a pump start, or a wiper failure. So every cause here carries a
<i>multi-parameter fingerprint</i>: what else moved, in what order, on what timescale.
That fingerprint is the testable part.</p>
<p><a href="{first}/">Start reading &rarr;</a> &nbsp;·&nbsp;
<a href="graph/">Explore the graph &rarr;</a> &nbsp;·&nbsp;
<a href="offline/water-handbook.html">Download the whole book as one file &rarr;</a></p>
</div></div>
<div class="grid">{''.join(cards)}</div>"""
    write(SITE / "index.html",
          page(M, "", title, sub, home,
               crumb=f'{len(nodes)} nodes · {len(M["edges"])} links'))

    # ---- chapter pages
    for ch in M["chapters"]:
        ns = [n for n in nodes if n["chapter"] == ch["id"]]
        if not ns:
            continue
        rows = "".join(
            f'<a class="nrow" href="../../{n["id"]}/"><b>{type_badge(M, n["type"])}'
            f'{E(n["title"])}</b><span>{E(n["summary"])}</span></a>' for n in ns)
        body = (f'<div class="chaphead"><div class="op">'
                f'{figures.opener(ch["id"], ch.get("color", "#888"))}</div>'
                f'<h1>{E(ch["title"])}</h1><p>{E(ch.get("blurb", ""))}</p></div>'
                f'<div class="nodelist">{rows}</div>')
        write(SITE / "chapter" / ch["id"] / "index.html",
              page(M, "../../", f'{ch["title"]} · {title}', ch.get("blurb", ""), body,
                   active=ch["id"], crumb=ch["title"]))

    # ---- node pages
    for i, n in enumerate(nodes):
        prev = nodes[i - 1] if i else None
        nxt = nodes[i + 1] if i + 1 < len(nodes) else None
        ch = next((c for c in M["chapters"] if c["id"] == n["chapter"]), {})
        crumb = f'{ch.get("title", "")} · {M["types"].get(n["type"], {}).get("label", "")}'
        write(SITE / n["id"] / "index.html",
              page(M, "../", f'{n["title"]} · {title}', n["summary"],
                   node_article(M, n, "../", prev, nxt), active=n["id"], crumb=crumb))

    # ---- graph explorer
    gdata = json.dumps(graph_payload(M), ensure_ascii=False, separators=(",", ":")) \
        .replace("</", "<\\/")
    gbody = (f'<div id="gwrap"><canvas id="gcanvas" data-base="../"></canvas>'
             f'<div id="legend"><h4>Node types</h4><div id="legendbody"></div></div>'
             f'<div id="ghint">Drag to pan · scroll to zoom · click a node to open it</div>'
             f'<div id="gtip"></div></div>'
             f'<script id="gdata" type="application/json">{gdata}</script>')
    write(SITE / "graph" / "index.html",
          page(M, "../", f"Graph · {title}", "Interactive knowledge graph", gbody,
               crumb="Graph explorer", graph_on=True))

    return len(nodes) + len(M["chapters"]) + 2


# --------------------------------------------------------------------------- offline single file

OFFLINE_JS = r"""
const DB = JSON.parse(document.getElementById("kb").textContent);
const byId = Object.fromEntries(DB.nodes.map(n => [n.id, n]));
const $ = s => document.querySelector(s);
function esc(s){return String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));}
function show(id){
  const n = byId[id] || DB.nodes[0];
  document.querySelectorAll("#tree a").forEach(a=>a.classList.toggle("on",a.dataset.id===n.id));
  const a = document.querySelector('#tree a[data-id="'+CSS.escape(n.id)+'"]');
  if(a){a.closest("details").open = true; a.scrollIntoView({block:"nearest"});}
  $("#article").innerHTML = n.page;
  $("#crumb").textContent = n.crumb;
  window.scrollTo(0,0);
}
window.addEventListener("hashchange",()=>show(location.hash.slice(1)));
const mq = window.matchMedia("(prefers-color-scheme: dark)");
function theme(t){document.documentElement.dataset.theme=t;$("#themeb").textContent=t==="dark"?"Light":"Dark";}
theme(mq.matches?"dark":"light");
document.addEventListener("click",e=>{
  if(e.target.id==="themeb")theme(document.documentElement.dataset.theme==="dark"?"light":"dark");
  if(e.target.id==="menub")$("#sidebar").classList.toggle("open");
  if(e.target.closest("#tree a")&&innerWidth<=900)$("#sidebar").classList.remove("open");
});
const search=$("#search");
search.addEventListener("input",()=>{
  const q=search.value.trim().toLowerCase(); let total=0;
  document.querySelectorAll(".chap").forEach(ch=>{
    let shown=0;
    ch.querySelectorAll("li").forEach(li=>{
      const a=li.querySelector("a");
      const hit=!q||a.dataset.t.includes(q)||a.dataset.s.includes(q)||byId[a.dataset.id].text.includes(q);
      li.style.display=hit?"":"none"; if(hit)shown++;
    });
    ch.style.display=shown?"":"none"; ch.querySelector(".cnt").textContent=shown;
    if(q)ch.open=true; total+=shown;
  });
  $("#nores").style.display=total?"none":"block";
});
document.addEventListener("keydown",e=>{
  if(e.key==="/"&&document.activeElement!==search){e.preventDefault();search.focus();}
  if(e.key==="Escape"&&document.activeElement===search){search.value="";search.dispatchEvent(new Event("input"));search.blur();}
});
show(location.hash.slice(1));
"""


def build_offline(M):
    """The whole book as one self-contained file, with hash routing."""
    css = (ASSETS_SRC / "style.css").read_text(encoding="utf-8")
    icon = (ASSETS_SRC / "favicon.svg").read_text(encoding="utf-8")
    FAVICON_DATA_URI = "data:image/svg+xml;utf8," + urllib.parse.quote(icon)
    nodes = M["nodes"]
    payload_nodes = []
    for i, n in enumerate(nodes):
        prev = nodes[i - 1] if i else None
        nxt = nodes[i + 1] if i + 1 < len(nodes) else None
        ch = next((c for c in M["chapters"] if c["id"] == n["chapter"]), {})
        # base "#" turns page URLs into "#<id>/" and "#chapter/<cid>/";
        # inside one file both collapse to a plain hash anchor.
        art = node_article(M, n, "#", prev, nxt)
        art = re.sub(r'href="#(?:chapter/)?([a-z0-9\-]+)/"', r'href="#\1"', art)
        payload_nodes.append({
            "id": n["id"], "title": n["title"], "summary": n["summary"],
            "chapter": n["chapter"], "page": art,
            "crumb": f'{ch.get("title","")} · {M["types"].get(n["type"],{}).get("label","")}',
            "text": re.sub(r"<[^>]+>", " ", n["body"]).lower(),
        })
    data = json.dumps({"nodes": payload_nodes}, ensure_ascii=False,
                      separators=(",", ":")).replace("</", "<\\/")

    tree = ['<nav id="tree">']
    for ch in M["chapters"]:
        ns = [n for n in nodes if n["chapter"] == ch["id"]]
        if not ns:
            continue
        tree.append(f'<details class="chap" open><summary><span class="dot" '
                    f'style="background:{ch.get("color","#888")}"></span>{E(ch["title"])}'
                    f'<span class="cnt">{len(ns)}</span></summary><ul>')
        for n in ns:
            tree.append(f'<li><a href="#{n["id"]}" data-id="{n["id"]}" '
                        f'data-t="{E(n["title"].lower())}" data-s="{E(n["summary"].lower())}">'
                        f'{E(n["title"])}</a></li>')
        tree.append("</ul></details>")
    tree.append('<p class="nores" id="nores" style="display:none">No matches.</p></nav>')

    title = M["book"].get("title", "Handbook")
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)} — offline edition</title>
<link rel="icon" href="{FAVICON_DATA_URI}" type="image/svg+xml">
<style>
{css}
#sidebar{{position:sticky;top:0;height:100vh}}
</style>
</head>
<body>
<div id="app">
<aside id="sidebar">
  <div class="brand"><h1>{E(title)}</h1><p>{E(M["book"].get("subtitle",""))} · offline edition</p></div>
  <div class="searchwrap"><input id="search" type="search" placeholder="Search the whole book&nbsp;&nbsp;(press /)" autocomplete="off"></div>
  {''.join(tree)}
</aside>
<div id="main">
  <div id="bar"><button class="tbtn" id="menub">Menu</button>
  <span class="spacer"></span><span class="crumb" id="crumb"></span>
  <button class="tbtn" id="themeb">Dark</button></div>
  <article id="article"></article>
</div></div>
<script id="kb" type="application/json">{data}</script>
<script>{OFFLINE_JS}</script>
</body>
</html>
"""


# --------------------------------------------------------------------------- main

def main() -> int:
    ap = argparse.ArgumentParser(description="Build the water handbook.")
    ap.add_argument("--strict", action="store_true", help="treat warnings as failures")
    args = ap.parse_args()

    book = load_yaml(CONTENT / "book.yaml")
    sources = load_yaml(CONTENT / "sources.yaml")
    edges = load_yaml(CONTENT / "edges.yaml")
    nodes = load_nodes()
    M = build_model(book, sources, edges, nodes)

    for w in warnings:
        print(f"  warn: {w}", file=sys.stderr)
    for e in errors:
        print(f" ERROR: {e}", file=sys.stderr)
    if errors:
        print(f"\nBuild failed: {len(errors)} error(s).", file=sys.stderr)
        return 1
    if args.strict and warnings:
        print(f"\nBuild failed (--strict): {len(warnings)} warning(s).", file=sys.stderr)
        return 1

    pages = build_site(M)
    offline = SITE / "offline" / "water-handbook.html"
    write(offline, build_offline(M))

    n_fig = sum(n["body"].count('class="figbox"') for n in M["nodes"])
    total_kb = sum(p.stat().st_size for p in SITE.rglob("*") if p.is_file()) / 1024
    print(f"Built site/ -- {pages} pages")
    print(f"  {len(M['nodes'])} nodes, {len(M['edges'])} edges, {len(M['chapters'])} chapters, "
          f"{len(M['sources'])} sources, {n_fig} figures")
    print(f"  offline copy: {offline.relative_to(ROOT)} ({offline.stat().st_size/1024:.0f} KB)")
    print(f"  total {total_kb:.0f} KB, {len(warnings)} warning(s)")
    print(f"\n  preview:  python3 -m http.server -d site 8000")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
