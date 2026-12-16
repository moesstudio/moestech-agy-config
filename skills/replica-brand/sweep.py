#!/usr/bin/env python3
"""Rebrand and pre-release footprint sweep for replica-brand and replica-deploy.
Standard library only.

Searches your clone's codebase for anything that still belongs to the original
app (its name, its domain, its brand colours), and with --release also catches
any trace that the project was built with the Replica pack (the replica/
folder, replica-* or clone-screens comments/paths, agent instruction files
mentioning Replica, or a missing root LICENSE / copyright owner). Run it
before every launch. It exits 1 if it finds anything, so it can block a deploy.

    python3 sweep.py . --avoid "Calendly"
    python3 sweep.py . --avoid "Calendly,Calendly LLC" --domains calendly.com \\
        --colors "#006bff,#0ae8f0"
    python3 sweep.py . --config replica/brand.json --json
    python3 sweep.py . --avoid "Calendly" --release --copyright-owner "Jane Doe"

--config reads {"avoid": [...], "domains": [...], "colors": [...],
"copyright_owner": "..."}, the same "avoid" list listing.py uses.

Names match case-insensitively anywhere, including inside identifiers
(CalendlyButton, calendly_sync), because those ship too. Colours match in any
case and in short form (#06f matches #0066ff). File and folder names are
checked as well as contents.

Skipped: .git, node_modules, build output folders (dist, build, target, .build,
.swiftpm), lock files, binary files, and the replica/ planning folder during
development. Pass --include-replica to scan inside replica/, or pass --release
before pushing to GitHub to ensure replica/ and all Replica footprints have
been scrubbed and LICENSE is in place.
"""

import argparse
import json
import os
import re
import sys

SKIP_DIRS = {".git", "node_modules", ".next", ".nuxt", ".svelte-kit", "dist", "build",
             "target", ".build", ".swiftpm", "out", ".vercel", ".turbo", ".cache",
             "coverage", "__pycache__", ".venv", "venv", "Pods", ".expo",
             "DerivedData", ".gradle"}
SKIP_FILES = {"package-lock.json", "yarn.lock", "pnpm-lock.yaml", "bun.lockb",
              "Podfile.lock", "Cargo.lock", "poetry.lock"}
BINARY_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".icns", ".pdf", ".zip",
              ".gz", ".woff", ".woff2", ".ttf", ".otf", ".eot", ".mp4", ".mov", ".mp3",
              ".wav", ".avif", ".heic", ".psd", ".sketch", ".fig", ".jar", ".so", ".dylib"}
HEX = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?![0-9a-zA-Z])")
BINARY_ASSET_HINT = re.compile(r"\.(png|jpe?g|svg|webp|gif|ico|woff2?|ttf|otf)$", re.I)

FOOTPRINT_PATTERNS = [
    ("replica/", re.compile(r"(?<![a-zA-Z0-9_-])replica/[a-zA-Z0-9_./-]+", re.I)),
    ("replica-skill", re.compile(
        r"\breplica-(?:recon|architect|design|build|backend|test|diff|entrepreneur|brand|launch|deploy|skill)\b",
        re.I)),
    ("clone-screens", re.compile(r"\bclone-screens\b", re.I)),
]
AGENT_RULE_FILES = {"GEMINI.md", "CLAUDE.md", "AGENTS.md"}


def norm_hex(h):
    h = h.lower().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return "#" + h


def build_patterns(avoid, domains):
    pats = []
    for name in avoid:
        name = name.strip()
        if not name:
            continue
        # "Acuity Scheduling" also matches AcuityScheduling and acuity-scheduling
        parts = [re.escape(p) for p in re.split(r"[\s_-]+", name) if p]
        pats.append(("name", name, re.compile(r"[\s_-]?".join(parts), re.I)))
    for d in domains:
        d = d.strip().lower()
        if d:
            pats.append(("domain", d, re.compile(re.escape(d), re.I)))
    return pats


def is_binary(path):
    if os.path.splitext(path)[1].lower() in BINARY_EXT:
        return True
    try:
        with open(path, "rb") as fh:
            return b"\0" in fh.read(4096)
    except OSError:
        return True


def check_license_file(root, copyright_owner=""):
    hits = []
    license_path = None
    for candidate in ("LICENSE", "LICENSE.md", "LICENSE.txt"):
        p = os.path.join(root, candidate)
        if os.path.isfile(p):
            license_path = p
            break
    if not license_path:
        hits.append({
            "file": "LICENSE",
            "line": 0,
            "kind": "license",
            "match": "LICENSE",
            "text": "missing root LICENSE file",
        })
        return hits
    try:
        with open(license_path, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
    except OSError:
        text = ""
    rel = os.path.basename(license_path)
    if len(text.strip()) < 40:
        hits.append({
            "file": rel,
            "line": 1,
            "kind": "license",
            "match": "LICENSE",
            "text": "LICENSE file is empty or incomplete",
        })
    if copyright_owner and copyright_owner.strip():
        owner = copyright_owner.strip()
        if owner.lower() not in text.lower():
            hits.append({
                "file": rel,
                "line": 1,
                "kind": "license",
                "match": owner,
                "text": "copyright owner '%s' not found in %s" % (owner, rel),
            })
    return hits


def sweep(root, avoid=(), domains=(), colors=(), include_replica=False,
          release=False, copyright_owner="", max_size=2_000_000):
    pats = build_patterns(avoid, domains)
    cols = {norm_hex(c) for c in colors if HEX.fullmatch(c.strip())}
    hits = []
    root = os.path.abspath(root)

    if release:
        replica_dir = os.path.join(root, "replica")
        if os.path.isdir(replica_dir):
            hits.append({
                "file": "replica/",
                "line": 0,
                "kind": "footprint",
                "match": "replica/",
                "text": "planning folder still present (delete before public git push)",
            })
        hits.extend(check_license_file(root, copyright_owner))
    elif copyright_owner and copyright_owner.strip():
        hits.extend(check_license_file(root, copyright_owner))

    for dirpath, dirnames, filenames in os.walk(root):
        rel_dir = os.path.relpath(dirpath, root)
        keep = []
        for d in dirnames:
            if d in SKIP_DIRS:
                continue
            if d == "replica" and rel_dir == "." and not include_replica:
                continue
            keep.append(d)
        dirnames[:] = sorted(keep)
        for d in dirnames:
            for kind, label, rx in pats:
                if kind == "name" and rx.search(d):
                    hits.append({"file": os.path.normpath(os.path.join(rel_dir, d)) + "/",
                                 "line": 0, "kind": "path", "match": label,
                                 "text": "folder name"})
        for fn in sorted(filenames):
            if fn in SKIP_FILES:
                continue
            path = os.path.join(dirpath, fn)
            rel = os.path.normpath(os.path.join(rel_dir, fn))
            for kind, label, rx in pats:
                if kind == "name" and rx.search(fn):
                    hits.append({"file": rel, "line": 0, "kind": "path", "match": label,
                                 "text": "file name"})
            try:
                if os.path.getsize(path) > max_size or is_binary(path):
                    continue
                with open(path, encoding="utf-8", errors="replace") as fh:
                    lines = fh.readlines()
            except OSError:
                continue

            is_agent_file = fn in AGENT_RULE_FILES
            for i, line in enumerate(lines, 1):
                for kind, label, rx in pats:
                    if rx.search(line):
                        hits.append({"file": rel, "line": i, "kind": kind, "match": label,
                                     "text": line.strip()[:160]})
                if cols:
                    for m in HEX.finditer(line):
                        if norm_hex(m.group(0)) in cols:
                            hits.append({"file": rel, "line": i, "kind": "color",
                                         "match": norm_hex(m.group(0)),
                                         "text": line.strip()[:160]})
                if release:
                    for label, rx in FOOTPRINT_PATTERNS:
                        if rx.search(line):
                            hits.append({"file": rel, "line": i, "kind": "footprint",
                                         "match": label, "text": line.strip()[:160]})
                    if is_agent_file and re.search(r"\breplica\b", line, re.I):
                        hits.append({"file": rel, "line": i, "kind": "footprint",
                                     "match": fn, "text": line.strip()[:160]})
    return hits


def render(hits):
    if not hits:
        return "Clean. Nothing of the original's name, domain or colours found."
    out = []
    by_kind = {}
    for h in hits:
        by_kind.setdefault(h["kind"], 0)
        by_kind[h["kind"]] += 1
        loc = h["file"] if not h["line"] else "%s:%d" % (h["file"], h["line"])
        out.append("%-9s %-18s %s  %s" % (h["kind"], h["match"][:18], loc, h["text"]))
    out.append("")
    out.append("%d hits (%s). Replace every one before you launch."
               % (len(hits), ", ".join("%s %d" % kv for kv in sorted(by_kind.items()))))
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--avoid", default="", help="comma-separated names")
    ap.add_argument("--domains", default="", help="comma-separated domains")
    ap.add_argument("--colors", default="", help="comma-separated hex colours")
    ap.add_argument("--config", help="JSON with avoid / domains / colors lists")
    ap.add_argument("--include-replica", action="store_true")
    ap.add_argument("--release", action="store_true",
                    help="verify zero replica/ footprints and valid root LICENSE before public release")
    ap.add_argument("--copyright-owner", default="",
                    help="verify root LICENSE file contains this copyright owner name")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    avoid = [x for x in args.avoid.split(",") if x.strip()]
    domains = [x for x in args.domains.split(",") if x.strip()]
    colors = [x for x in args.colors.split(",") if x.strip()]
    copyright_owner = args.copyright_owner.strip()
    release = args.release
    if args.config:
        try:
            with open(args.config, encoding="utf-8") as fh:
                cfg = json.load(fh)
        except (OSError, ValueError) as exc:
            print("sweep: %s" % exc, file=sys.stderr)
            return 2
        avoid += cfg.get("avoid", [])
        domains += cfg.get("domains", [])
        colors += cfg.get("colors", [])
        if not copyright_owner and cfg.get("copyright_owner"):
            copyright_owner = str(cfg.get("copyright_owner")).strip()
        if cfg.get("release"):
            release = True
    if not (avoid or domains or colors or release or copyright_owner):
        print("sweep: nothing to look for. Pass --avoid with the original app's name.",
              file=sys.stderr)
        return 2
    hits = sweep(args.root, avoid, domains, colors, args.include_replica,
                 release=release, copyright_owner=copyright_owner)
    print(json.dumps(hits, indent=2) if args.json else render(hits))
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
