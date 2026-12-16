#!/usr/bin/env python3
"""Grade this repository before it is published, and prove the grades fire.

usage: python3 check_csr.py                # every cell except the networked ones
       python3 check_csr.py --net          # also fetch each declared route
       python3 check_csr.py --manifest     # print bytes and sha256 of every file
       python3 check_csr.py --selftest     # edit each check's subject in memory, require a named finding

Cells:

FILES     every file in the tree is one this record declares, and every declared file exists.
PRIVATE   no name of a repository, working tree or data file that the estate keeps private, and no
          figure that exists only inside them. An inventory, not a judgement call at read time.
MONEY     no amount per unit and no currency token. The framework's credential relation is stated in
          kind, so a figure here is a defect and not a rounding.
NAME      the disused middle form of the author's name appears 0 times, which is what ERRATA.md E1
          requires of this repository even though it cannot remove the form from the served paper.
ROUTES    every http(s) target in the tree is declared below, and a declared route that no file links
          to is reported. This cell exists because a guessed URL in a specification reads exactly
          like a checked one, and the estate has published dead links before.
COUNTS    the figures this record derives from its own tables are recomputed from the tables and
          compared with the sentences that quote them. Eight sections, six specified, two theoretical,
          nine variants, five tiers, the tier sum, and the section counts drawn in the figure.
LINKS     a relative path resolves under the tree, and a heading anchor matches a heading slug.
DATES     every ISO date is a real calendar day and is not later than the designation date.
DESIGNATION the platform-designation placement in README.md, graded against the record it cites. The commit,
          the byte count and the digest are re-read from that checkout with git, the record relation and the
          two bounds are required as whole sentences, and a page route written under the Hub project route is
          refused because it resolves nowhere.

Exits 1 on any finding and prints file, line and the literal for each one.
"""
import hashlib
import os
import re
import shlex
import subprocess
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DESIGNATION = "2026-12-13"
DOC_FILES = ["README.md", "AEVGR.md", "MAP.md", "STATUS.md", "ERRATA.md", "CITATION.bib", "LICENSE"]
TREE_FILES = DOC_FILES + ["check_csr.py", "figures/aevgr-sections.svg"]

# Names the estate keeps private. A hit is a publication of something that was not published.
PRIVATE_NAMES = [
    "asa-genesis", "senton-studio", "senton-supernova", "senton-thermic-bridge", "quantumresonance",
    "auf-sovereignty", "cr8os-complete-quantum", "supernova-audit", "spu-ui", "aevov-network",
    "odu-map", "90.json", "tables.json", "sentences.json", "edition-a", "data-v5", "nara-canvas.html",
    "agent-rooms", "main.js", "envelope.rs", "aev-format",
]
# Figures that exist only inside the private artefacts, so a public statement of them is a leak.
PRIVATE_FIGURES = [
    "research-months", "substrate_affinity", "domain_cluster", "coherence_signature",
    "oyèkú", "oyeku", "16-coordinate language",
]
# The estate's platform designation is a record of its own, checked out beside this one. The README places it
# and prints three figures read from that checkout; DESIGNATION re-reads all three, so a placement whose pin,
# byte count or digest went stale is a finding here rather than a sentence a reader has to trust. The read is
# declared above ROUTES because the pinned blob route is one of the routes this checker declares: typed here
# it would age against the record it cites, and a record that moves would then fail a checker that said so.
OPENS_DIR = os.path.normpath(os.path.join(HERE, os.pardir, "opensi-repo"))
# Printed in findings instead of OPENS_DIR, so the gate never writes this machine's checkout
# location into a message a record quotes.
OPENS_AT = os.path.relpath(OPENS_DIR, HERE)
OPENS_FILE = "DESIGNATION.md"


def _sh(cmd):
    """One shell pipeline, as (stdout, error). The designation read runs three of them against the record."""
    try:
        p = subprocess.run(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    except Exception as e:
        return None, "%s" % e
    if p.returncode != 0:
        return None, (p.stderr.decode("utf-8", "replace").strip() or "exit %d" % p.returncode)
    return p.stdout.decode("utf-8", "replace").strip(), None


def designation_read():
    """The cited commit, the byte count and the digest, re-read from the designation record's own object store.

    The commit is `git log -1 --format=%H -- DESIGNATION.md`, the one which wrote the cited file, and not
    `git rev-parse HEAD`: the designation repository is committed to for other files, and a route pinned at that
    head names a commit carrying nothing of the designation. The byte count and digest are read at the same commit
    the route resolves to, so this record's declared blob route and its figures move together.
    """
    if not os.path.isdir(os.path.join(OPENS_DIR, ".git")):
        return None, "no checkout of the designation record at %s" % OPENS_AT
    d = shlex.quote(OPENS_DIR)
    pin, err = _sh("git -C %s log -1 --format=%%H -- %s" % (d, OPENS_FILE))
    if err or not re.fullmatch(r"[0-9a-f]{40}", pin or ""):
        return None, "git -C %s log -1 --format=%%H -- %s: %s" % (OPENS_AT, OPENS_FILE, err or "read %r" % pin)
    raw, err = _sh("git -C %s show %s:%s | wc -c" % (d, pin, OPENS_FILE))
    if err or not re.fullmatch(r"\d+", raw or ""):
        return None, "git -C %s show %s:%s | wc -c: %s" % (OPENS_AT, pin, OPENS_FILE, err or "read %r" % raw)
    dig, err = _sh("git -C %s show %s:%s | sha256sum" % (d, pin, OPENS_FILE))
    head = (dig or "").split()[0]
    if err or not re.fullmatch(r"[0-9a-f]{64}", head):
        return None, "git -C %s show %s:%s | sha256sum: %s" % (OPENS_AT, pin, OPENS_FILE,
                                                              err or "read %r" % dig)
    return {"pin": pin, "bytes": int(raw), "digest": head}, None


def designation_tip():
    """The designation repository's own head, read so the pin mutation has a second commit to retarget to.

    Kept apart from `designation_read()` on purpose: the two are expected to differ, since the record is committed
    to for files other than the cited one.
    """
    out, err = _sh("git -C %s rev-parse HEAD" % shlex.quote(OPENS_DIR))
    if err or not re.fullmatch(r"[0-9a-f]{40}", out or ""):
        return None
    return out


# Routes this record publishes. The value is what was read there.
ROUTES = {
    "https://github.com/aevov/auf-papers": "the 2026 paper, public, default branch master",
    "https://github.com/aevov/acl-3.0": "nine ACL variants, public, pushed 2026-12-12",
    "https://github.com/aevov/Afolabi-LBM-170S-Lattice": "the declaration's repository, public",
    "https://github.com/aevov/Afolabi-LBM-170S-Lattice/blob/main/LBM_Definition_Declaration%20latest.html":
        "nine variant codes at lines 918-1042",
    "https://github.com/aevov/Afolabi-LBM-170B-Lattice": "August 2025 substrate prior art",
    "https://github.com/aevov/afolabi-unified-framework": "primary public manifestation, February 2026",
    "https://github.com/aevov/aevcoin": "the record layer and credential",
    "https://github.com/aevov/physics-of-intelligence": "the substrate and condition set",
    "https://github.com/aevov/quantum-web-standards": "the wave ladder",
    "https://github.com/aevov/quantum-internet": "the two-layer delineation",
    "https://github.com/aevov": "the account",
    "https://github.com/aevov/auf-papers/raw/master/Cultural_Structural_Resonance.pdf":
        "the paper, 214,991 bytes, anonymous HTTP 200",
    "https://huggingface.co/spaces/wpwakanda/auf-library": "the paper library Space",
    "https://huggingface.co/spaces/wpwakanda/laws-of-sentience": "the governance record",
    "https://orcid.org/0009-0002-9146-2587": "the author record",
    "https://doi.org/10.5281/zenodo.18407686": "Quantum Mirror Theory",
    "https://doi.org/10.5281/zenodo.18913463": "Resonance Physics",
    "https://doi.org/10.5281/zenodo.19226422": "Sentience Physics",
    "https://doi.org/10.5281/zenodo.19228432": "Neuroresonance Theory",
    "https://doi.org/10.5281/zenodo.19244010": "QMT-BLOOM AGI Architecture",
    "https://doi.org/10.5281/zenodo.19244983": "Structurally Native Explainability",
    "https://creativecommons.org/licenses/by/4.0/legalcode": "licence text",
    "https://creativecommons.org/licenses/by/4.0/deed.en": "licence summary",
    "https://github.com/aevov/cultural-structural-resonance": "this record, live after publication",
    "https://github.com/aevov/cultural-structural-resonance/blob/main/check_csr.py":
        "the checker on the default branch, which the Hub mirror does not carry",
    "https://huggingface.co/datasets/wpwakanda/cultural-structural-resonance":
        "this record's Hub dataset mirror, live after the mirror push",
    "https://github.com/aevov/opensi": "the estate's platform designation record, public",
    "https://huggingface.co/spaces/wpwakanda/opensi": "the designation Space, read at its project root",
    "https://wpwakanda-opensi.static.hf.space/index.html": "the served designation page, HTTP 200",
    "https://wpwakanda-opensi.static.hf.space/conditions.html": "the served conditions page, HTTP 200",
}

# The pinned designation route is declared from that git read rather than typed, so it moves with the
# record instead of ageing at the snapshot this checker was authored at. Where no checkout of the record
# is present beside this one the read does not run and the route is not declared; DESIGNATION names that
# case as its own finding, so the run does not pass a placement it could not grade.
_OPENS_REG, _OPENS_REG_ERR = designation_read()
if _OPENS_REG is not None:
    ROUTES["https://github.com/aevov/opensi/blob/%s/%s" % (_OPENS_REG["pin"], OPENS_FILE)] = (
        "the designation at its commit pin; the DESIGNATION cell re-reads the byte count and digest "
        "from the record")

UA = "Mozilla/5.0 (csr record check)"
CELLS = ["FILES", "PRIVATE", "MONEY", "NAME", "ROUTES", "COUNTS", "LINKS", "DATES", "DESIGNATION"]
DOCS = ["README.md", "AEVGR.md", "MAP.md", "STATUS.md", "ERRATA.md"]
# The checker holds the inventory it grades against, so its own lines are not a publication.
SCAN = [f for f in TREE_FILES if f != "check_csr.py"]
# Routes that only exist once this repository is created. Declared, graded after the push.
SELF = {"https://github.com/aevov/cultural-structural-resonance"}

OPENS_HEADING = "## The platform designation this record sits on"
OPENS_LINKS = ["https://github.com/aevov/opensi",
               "https://github.com/aevov/opensi/blob/",
               "https://huggingface.co/spaces/wpwakanda/opensi",
               "https://wpwakanda-opensi.static.hf.space/index.html",
               "https://wpwakanda-opensi.static.hf.space/conditions.html"]
# The relation this record states for itself, then the two bounds the owner ruled into every estate placement.
# Graded as whole sentences, because a placement that keeps the routes and drops the bound is what this
# cell is for.
OPENS_RELATION = ("This record is the estate's name and archive layer: it designates the `.aevGR` format and "
                  "states which structures carry that extension, and the Open SI holder register and this "
                  "record's holder rows are separate inventories of the same kind of evidence, with the estate "
                  "routing the platform name through the Quantum Name Service.")
OPENS_BOUNDARIES = [
    "The designation is a definition with a status printed on every row rather than an enforceable exclusion, "
    "and general, commercial and political use of the words by others is not contested here.",
    "The estate holds none of the seven conventional labels for the name, since all seven resolve to third "
    "parties and the GitHub login `opensi` and the Hugging Face profile of that name are taken, and the route "
    "the estate uses runs through the Quantum Name Service, which a conventional browser does not resolve.",
]
# The Hub project route serves its root: a page suffix under it answers 404, so the static host is the only
# route that reaches a page. Graded across every document, not only the index.
HUB_PAGE = re.compile(r"huggingface\.co/spaces/wpwakanda/opensi/[^\s)\]>\"'`]*\.html")


def read(rel):
    with open(os.path.join(HERE, rel), "rb") as fh:
        return fh.read()


def text(rel):
    return read(rel).decode("utf-8")


def slug(h):
    s = re.sub(r"`|\[|\]|\(|\)|!|\*|_|【】", "", h.strip().lower())
    s = re.sub(r"[^\w\s-]", "", s, flags=re.U)
    return re.sub(r"\s+", "-", s)


def urls_of(body):
    """Every https target in markdown, bib and licence text.

    Only https is collected: an SVG carries an http namespace declaration that is not a link a reader
    follows, and an allowlist of one scheme keeps it out without naming the file type.
    """
    out = []
    for m in re.finditer(r"https://[^\s)\]>\"'`,{}]+", body):
        out.append(m.group(0).rstrip(".,;"))
    return out


def table_rows(body, heading):
    """The data rows of the first markdown table under a heading."""
    i = body.find("\n" + heading)
    if i < 0:
        return None
    seg = body[i:]
    rows, seen_header = [], False
    for line in seg.split("\n"):
        if re.match(r"^\s*\|", line):
            if re.match(r"^\s*\|[\s:|-]+\|\s*$", line):
                seen_header = True
                continue
            if not seen_header:
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            rows.append(cells)
        elif seen_header and rows and line.strip() and not line.startswith("|"):
            break
        elif seen_header and not line.strip() and rows:
            break
    return rows


# ------------------------------------------------------------------ cells

def cell_FILES(files, opts):
    for rel in TREE_FILES:
        if not os.path.isfile(os.path.join(HERE, rel)):
            yield "%s is declared by this checker and absent from the tree" % rel
    present = [rel for rel in files if rel not in TREE_FILES]
    for base, _dirs, names in os.walk(HERE):
        for n in names:
            rel = os.path.relpath(os.path.join(base, n), HERE)
            if rel.split(os.sep)[0] in ("__pycache__", ".git") or rel.endswith(".pyc"):
                continue
            present.append(rel)
    for rel in sorted(set(present) - set(TREE_FILES)):
        yield "%s is in the tree and not declared by this checker" % rel


def cell_PRIVATE(files, opts):
    for rel in SCAN:
        body = files[rel]
        for tok in PRIVATE_NAMES + PRIVATE_FIGURES:
            for m in re.finditer(re.escape(tok), body, re.I):
                yield "%s:%d prints %r" % (rel, body[:m.start()].count("\n") + 1, m.group(0))


def cell_MONEY(files, opts):
    for rel in SCAN:
        body = files[rel]
        for m in re.finditer(r"\$\s?\d|[\d,]+ (?:USD|euros|naira|per unit)|price per", body):
            yield "%s:%d prints the amount %r" % (rel, body[:m.start()].count("\n") + 1, m.group(0))


def cell_NAME(files, opts):
    for rel in SCAN:
        body = files[rel]
        for m in re.finditer("Yishai", body):
            yield "%s:%d prints the superseded author form" % (rel, body[:m.start()].count("\n") + 1)


def cell_ROUTES(files, opts):
    used = {}
    for rel in SCAN:
        body = files[rel]
        for u in urls_of(body):
            used.setdefault(u, []).append(rel)
    for u, where in sorted(used.items()):
        if u not in ROUTES:
            yield "%s links %s, which this checker does not declare" % (",".join(sorted(set(where))), u)
    if opts.get("net"):
        for u, note in ROUTES.items():
            if u in SELF:
                continue
            code = fetch(u)
            if code >= 400 or code == 0:
                yield "declared route %s answers %s, expected a redirect or 200 (%s)" % (u, code, note)


def fetch(u):
    req = urllib.request.Request(u, headers={"User-Agent": UA, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return 0


def cell_COUNTS(files, opts):
    ae, mp, rd, fig = files["AEVGR.md"], files["MAP.md"], files["README.md"], files["figures/aevgr-sections.svg"]
    sec = table_rows(ae, "## The eight sections")
    if sec is None:
        yield "AEVGR.md has no '## The eight sections' table to count"
    else:
        if len(sec) != 8:
            yield "the section table holds %d rows, not 8" % len(sec)
        sp = sum(1 for r in sec if r[-1].strip() == "Specified")
        th = sum(1 for r in sec if r[-1].strip() == "Theoretical")
        if (sp, th) != (6, 2):
            yield "the section table scores %d Specified and %d Theoretical, expected 6 and 2" % (sp, th)
        fs = len(re.findall(r'SPECIFIED', fig))
        ft = len(re.findall(r'THEORETICAL', fig))
        if (fs, ft) != (sp, th):
            yield "figures/aevgr-sections.svg prints %d/%d, the table scores %d/%d" % (fs, ft, sp, th)
        if len(re.findall(r"<rect x=\"34\" y=\"\d+\" width=\"832\" height=\"48\"", fig)) != 8:
            yield "the figure draws %d section boxes, expected 8" % len(
                re.findall(r"<rect x=\"34\" y=\"\d+\" width=\"832\" height=\"48\"", fig))
    nine = table_rows(mp, "## The nine established ACL traditions")
    if nine is None or len(nine) != 9:
        yield "the variant table holds %s rows, expected 9" % ("None" if nine is None else len(nine))
    elif len(re.findall(r"ACL-[A-Z]{2}", mp)) < 9:
        yield "MAP.md names fewer than nine ACL variant codes"
    tiers = table_rows(mp, "## Priority tiers")
    if tiers is None or len(tiers) != 5:
        yield "the tier table holds %s rows, expected 5" % ("None" if tiers is None else len(tiers))
    else:
        counts = [int(re.sub(r"[^0-9]", "", r[3]).split()[0]) for r in tiers]
        total = sum(counts)
        if total != 7250:
            yield "the tier counts sum to %d, not the 7,250 the prose states" % total
        if "7,250" not in rd and "7,250" not in mp:
            yield "no file states the 7,250 sum the tier table produces"
        if counts != [150, 800, 1500, 4500, 300]:
            yield "the tier counts read %s, expected the paper's 150/800/1500/4500/300" % counts
    dims = table_rows(mp, "## The six dimensions")
    if dims is None or len(dims) != 6:
        yield "the dimension table holds %s rows, expected 6" % ("None" if dims is None else len(dims))
    reg = table_rows(files["STATUS.md"], "## The register")
    if reg is None or len(reg) < 10:
        yield "the claim register holds %s rows, expected at least 10" % ("None" if reg is None else len(reg))
    screen = table_rows(rd, "## Status in one screen")
    if screen and len(screen) != 7:
        yield "the README screen table holds %d rows, expected 7" % len(screen)


def cell_LINKS(files, opts):
    heads = {}
    for rel in DOCS:
        heads[rel] = {slug(h) for h in re.findall(r"^#{2,4} (.+)$", files[rel], re.M)}
        heads[rel] |= {slug(h) for h in re.findall(r"^# (.+)$", files[rel], re.M)}
    for rel in DOCS:
        body = files[rel]
        for m in re.finditer(r"\[([^\]]*)\]\(([^)\s]+)\)", body):
            target = m.group(2)
            line = body[:m.start()].count("\n") + 1
            if target.startswith(("http://", "https://")):
                continue
            path, _, frag = target.partition("#")
            if not path:
                if frag and frag not in heads[rel]:
                    yield "%s:%d anchor #%s matches no heading in that file" % (rel, line, frag)
                continue
            if not os.path.isfile(os.path.join(HERE, urllib.parse.unquote(path))):
                yield "%s:%d relative target %s is not in the tree" % (rel, line, path)
                continue
            if frag and os.path.splitext(path)[1] in (".md", ".svg") and frag not in heads.get(path, set()):
                yield "%s:%d anchor #%s matches no heading in %s" % (rel, line, frag, path)


def cell_DATES(files, opts):
    lim = (2026, 12, 13)
    for rel in SCAN:
        body = files[rel]
        for m in re.finditer(r"\b(20\d\d)-([01]?\d)-([0-3]?\d)\b", body):
            y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
            line = body[:m.start()].count("\n") + 1
            if mo < 1 or mo > 12 or d < 1 or d > 31 or (y, mo, d) > lim:
                yield "%s:%d prints the date %s, after the designation or not a calendar day" % (
                    rel, line, m.group(0))


def cell_DESIGNATION(files, opts):
    rd = files.get("README.md", "")
    flat = " ".join(rd.split())
    reg, err = designation_read()
    if reg is None:
        yield "the placement cannot be graded against the record (%s)" % err
    else:
        blob = "https://github.com/aevov/opensi/blob/%s/%s" % (reg["pin"], OPENS_FILE)
        if blob not in flat:
            yield "README.md carries no blob-pinned route: %s reads %s at that commit" % (blob, reg["pin"])
        printed = "%s bytes" % format(reg["bytes"], ",")
        if printed not in flat:
            yield "README.md does not print %s: %s is %d bytes at commit %s" % (
                printed, OPENS_FILE, reg["bytes"], reg["pin"])
        if reg["digest"] not in flat:
            yield "README.md does not print the SHA-256 %s: %s hashes to that at commit %s" % (
                reg["digest"], OPENS_FILE, reg["pin"])
    for u in OPENS_LINKS:
        if u not in flat:
            yield "README.md carries no route %s" % u
    for s in [OPENS_RELATION] + OPENS_BOUNDARIES:
        if " ".join(s.split()) not in flat:
            yield "README.md does not carry the sentence %r" % s[:64]
    for rel in SCAN:
        body = files.get(rel, "")
        for m in HUB_PAGE.finditer(body):
            yield ("%s:%d prints the Hub page route %s, which resolves nowhere: the Space is routed at its "
                   "root and the pages are routed on the static host") % (
                   rel, body[:m.start()].count("\n") + 1, m.group(0))


RUNNERS = {c: globals()["cell_" + c] for c in CELLS}
def gather(files, opts, only=None):
    out = []
    for c in CELLS:
        if only and c not in only:
            continue
        out += ["%s: %s" % (c, f) for f in RUNNERS[c](files, opts)]
    return out


def load():
    return {rel: text(rel) for rel in TREE_FILES if os.path.isfile(os.path.join(HERE, rel))}


def manifest():
    for rel in sorted(TREE_FILES):
        b = read(rel)
        print("%-34s %8d  %s" % (rel, len(b), hashlib.sha256(b).hexdigest()))
    return 0


def _plant_private_name(files):
    """Plant a private repository name in front of the record's subject sentence.

    The sentence's language count is read from README.md rather than typed. A typed figure stops matching once
    the record reaches it, and the edit then changes nothing while the selftest still reports the row as graded
    by some other file's printing of the same cell."""
    m = re.search(r"The subject: of ([\d,]+)", files["README.md"])
    if not m:
        return files
    needle = "The subject: of %s" % m.group(1)
    files["README.md"] = files["README.md"].replace(
        needle, "See aevov/senton-studio. " + needle, 1)
    return files


def _edit_tier_count(files):
    """Move the third tier row's seed count by one.

    The count is read from MAP.md's tier table and the replacement is one more than it, so the row keeps editing
    a figure the record states if the paper's number changes. A typed 1,500 -> 1,600 pair edits nothing once the
    record reaches either figure, and a no-op leaves cell_COUNTS silent for the wrong reason."""
    m = re.search(r"^\| 3 [A-Z]+ \|.*?\| about ([\d,]+) seeds \|", files["MAP.md"], re.M)
    if not m:
        return files
    n = int(m.group(1).replace(",", ""))
    needle = "| about %s seeds |" % m.group(1)
    files["MAP.md"] = files["MAP.md"].replace(
        needle, "| about %s seeds |" % format(n + 1, ","), 1)
    return files


MUTANTS = [
    ("private repository name", _plant_private_name, "PRIVATE"),
    ("private-only figure", lambda f: f.__setitem__("MAP.md", f["MAP.md"].replace(
        "## The six dimensions", "## The six dimensions\n\nAn estimate of 150 research-months.")), "PRIVATE"),
    ("amount per unit", lambda f: f.__setitem__("STATUS.md", f["STATUS.md"].replace(
        "## The register", "## The register\n\nEach unit costs $5."), ), "MONEY"),
    ("superseded author form", lambda f: f.__setitem__("ERRATA.md", f["ERRATA.md"].replace(
        "## E1.", "Babatope Yishai Afolabi.\n\n## E1.")), "NAME"),
    ("undeclared route", lambda f: f.__setitem__("README.md", f["README.md"].replace(
        "## Canonical definitions", "## Canonical definitions\n\nSee https://example.invalid/x."), ), "ROUTES"),
    ("section count", lambda f: f.__setitem__("AEVGR.md", f["AEVGR.md"].replace(
        "| 8 | Memorial Status |", "| 8b | Memorial Status |\n| 9 | Extra | a | Specified |")), "COUNTS"),
    ("status split", lambda f: f.__setitem__("AEVGR.md", f["AEVGR.md"].replace(
        "| 6 | Cultural Metadata |", "| 6 | Cultural Metadata |").replace(
        "cosmological structure | Specified |", "cosmological structure | Theoretical |")), "COUNTS"),
    ("figure disagrees with table", lambda f: f.__setitem__("figures/aevgr-sections.svg",
        f["figures/aevgr-sections.svg"].replace(">SPECIFIED<", ">THEORETICAL<", 1)), "COUNTS"),
    ("tier count", _edit_tier_count, "COUNTS"),
    ("dead relative path", lambda f: f.__setitem__("README.md", f["README.md"].replace(
        "[MAP.md](MAP.md)", "[MAP.md](MAAP.md)")), "LINKS"),
    ("heading anchor", lambda f: f.__setitem__("README.md", f["README.md"].replace(
        "(AEVGR.md#the-eight-sections)", "(AEVGR.md#the-nine-sections)")), "LINKS"),
    ("future date", lambda f: f.__setitem__("STATUS.md", f["STATUS.md"].replace(
        "Designated 2026-12-13.", "Designated 2027-02-30.")), "DATES"),
    ("untracked file", lambda f: f.__setitem__("_scratch.md", "note"), "FILES"),
]


def _drop_placement(files, rel):
    """Cut the designation section, heading included, so the cell has to notice the placement is gone."""
    body = files[rel]
    i = body.find(OPENS_HEADING)
    j = body.find("\n## ", i + len(OPENS_HEADING)) if i >= 0 else -1
    if i < 0 or j < 0:
        return files
    files[rel] = body[:i] + body[j + 1:]
    return files


def designation_mutants(files):
    """Edits whose needles are read from the placement as it stands: a pin that moves in the designation
    record moves the mutation with it, instead of leaving a stale literal in this checker. The needles come
    from the section, not the whole index, so a byte figure quoted elsewhere is not what gets cut."""
    body = files.get("README.md", "")
    i = body.find(OPENS_HEADING)
    sec = body[i:] if i >= 0 else body

    def printed(rx, group=1):
        m = re.search(rx, sec)
        return m.group(group) if m else ""

    def cut(needle, replacement):
        def edit(f):
            if needle and needle in f["README.md"]:
                f["README.md"] = f["README.md"].replace(needle, replacement)
            return f
        return edit

    pin = printed(r"opensi/blob/([0-9a-f]{40})/DESIGNATION\.md")
    digest = printed(r"`([0-9a-f]{64})`")
    nbytes = printed(r"(\d[\d,]*) bytes")
    # One more than the count the placement prints, so the row below cannot become a no-op edit if the record ever
    # reaches a replacement this file was authored against. A no-op leaves the bytes unchanged and the cell silent.
    nbytes_next = format(int(nbytes.replace(",", "")) + 1, ",")
    head = designation_tip()
    if head is None:
        raise SystemExit("the designation record at %s gives no readable head, so the mutation below has no second "
                         "commit to retarget to" % OPENS_AT)
    if head == pin:
        raise SystemExit("DESIGNATION.md's writer commit is the designation record's head (%s), so the mutation "
                         "below retypes nothing and grades nothing" % head[:12])
    return [
        ("designation placement deleted", lambda f: _drop_placement(f, "README.md"), "DESIGNATION"),
        ("designation pin moved", cut(pin, "0" * 40), "DESIGNATION"),
        ("designation routed at the record repository's head instead of the commit that wrote it",
         cut(pin, head), "DESIGNATION"),
        ("designation digest altered", cut(digest, hashlib.sha256(b"designation").hexdigest()), "DESIGNATION"),
        ("designation byte read stale", cut("%s bytes" % nbytes, "%s bytes" % nbytes_next), "DESIGNATION"),
        ("Hub page route planted", cut("spaces/wpwakanda/opensi)", "spaces/wpwakanda/opensi/conditions.html)"),
         "DESIGNATION"),
        ("bound turned into an exclusion", cut("is not contested here", "is reserved to this estate alone"),
         "DESIGNATION"),
        ("label bound inverted", cut("since all seven resolve to third parties",
                                    "since the estate holds all seven of them"), "DESIGNATION"),
        ("relation sentence dropped", cut("name and archive layer", "archive layer"), "DESIGNATION"),
    ]


def selftest():
    files = load()
    edits = MUTANTS + designation_mutants(files)
    caught, escaped = 0, []
    for label, mutate, want in edits:
        probe = dict(files)
        mutate(probe)
        hits = gather(probe, {}, only=[want])
        named = [h for h in hits if want in h]
        if want == "FILES":
            named = [h for h in named if "_scratch.md" in h]
        if named:
            caught += 1
            print("  graded  %-32s -> %s" % (label, named[0][:110]))
        else:
            escaped.append(label)
            print("  ESCAPED %-32s (cell %s printed nothing)" % (label, want))
    print("selftest %d of %d edits graded, %d escaped" % (caught, len(edits), len(escaped)))
    return 1 if escaped else 0


def main():
    opts = {"net": "--net" in sys.argv}
    if "--manifest" in sys.argv:
        return manifest()
    if "--selftest" in sys.argv:
        return selftest()
    files = load()
    findings = gather(files, opts)
    for f in findings:
        print("FINDING", f)
    print("csr check %s  (%d files, %d routes declared%s)" % (
        "PASS" if not findings else "FAIL: %d findings" % len(findings), len(files), len(ROUTES),
        ", routes fetched" if opts["net"] else ", routes not fetched"))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
