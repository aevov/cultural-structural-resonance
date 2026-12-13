# Errata and supersessions

Dated corrections this record carries against earlier artefacts of the same framework. Each row names
the artefact, the reading that produced it, and what supersedes it. Nothing here is a quiet edit: the
affected artefacts stay as published, and the correction lives in this file.

Reads below were taken 2026-12-12 and 2026-12-13, anonymously where an anonymous route exists.

## E1. Author name form, 2026-12-13

The published paper prints the disused middle form of the author's name three times: in the byline,
and in two attributions. The canonical form is Babatope Afolabi, matching ORCID
[0009-0002-9146-2587](https://orcid.org/0009-0002-9146-2587), by the owner's ruling of 2026-11-19.

The PDF's text layer cannot be corrected without changing the file, and the file is digest-pinned in
[aevov/auf-papers](https://github.com/aevov/auf-papers) at 214,991 bytes, sha256
`1c722f33965b08e5b767821a1f3275274f2b9f39b5531b5e156e8ad8ea17edad`. The PDF stays as served and this
row is the correction. Read the byline of that paper as Babatope Afolabi.

Public surfaces that still carry the disused form, counted rather than listed in full:

| Surface | Where | Hits |
|---|---|---|
| the paper PDF itself, and its extracted text layer | byline and two attributions | 3 |
| the [auf-library Space](https://huggingface.co/spaces/wpwakanda/auf-library) document pages and search indexes | `doc/cultural-structural-resonance.html`, `doc/lbm-definition-declaration.html`, seven further doc pages, `search/index.json`, `search/fulltext.json` | 12 files |
| [aevov/Afolabi-LBM-170S-Lattice](https://github.com/aevov/Afolabi-LBM-170S-Lattice/blob/main/LBM_Definition_Declaration%20latest.html) | the declaration's `meta name="author"` at line 10, and lines 645, 773, 792, 822, 892, 1426 | 7 lines |
| [aevov/afolabi-unified-framework](https://github.com/aevov/afolabi-unified-framework) | one embedded PDF's author metadata field, and one line of a paper file | 2 files |

The document pages and search indexes are generator output, so the fix is the generator's text
ingestion rather than the served files. The repository files above are listed so the next reader
knows the scope; correcting them in place is tracked separately from this record.

## E2. Zenodo citation form, 2026-12-13

The paper's closing line prints `DOIs: 10.5281/zenodo.18407686 · 19228431 · 19226422 · 19244010 ·
19244983`. Only the first is a resolvable DOI as written. A bare integer sent to doi.org answers HTTP
400, which was measured for all five on 2026-12-13. The resolvable forms are:

| As printed | Resolves | Record | Date read from the record |
|---|---|---|---|
| `10.5281/zenodo.18407686` | yes, directly | Quantum Mirror Theory | 2026-01-28 |
| `19228431` | after correction, `10.5281/zenodo.19228432` | Neuroresonance Theory | 2026-03-26 |
| `19226422` | after prefixing, `10.5281/zenodo.19226422` | Sentience Physics | 2026-03-25 |
| `19244010` | after prefixing, `10.5281/zenodo.19244010` | The QMT-BLOOM AGI Architecture | 2026-03-26 |
| `19244983` | after prefixing, `10.5281/zenodo.19244983` | Structurally Native Explainability | 2026-03-27 |

Two notes a citing reader needs. The integer printed as 19228431 answers a redirect to the record id
19228432, so the citation and the record identifier disagree. And each Zenodo record reports a
`metadata.dois` value one lower than its own record id, so quoting a DOI out of a Zenodo record's own
metadata gives a different integer from the one that resolves; cite the resolved form and the record
url together. A sixth DOI the framework uses for Resonance Physics, `10.5281/zenodo.18913463`,
resolves directly and is dated 2026-03-08.

## E3. The format's section names, 2026-12-13

Two renderings of the eight sections disagree in two places, so a reader comparing them needs the
ruling.

| Section | Paper §2 | Companion chapter rendering | This record |
|---|---|---|---|
| 1 | `.aevGR Header`, six fields including the primary ACL variant class | `Resonance Header`, five fields, no variant class | Header, six fields, from the paper |
| 2 | Epistemology Class | Glyph Primitive Set | Epistemology Class, from the paper |
| 3 to 8 | Coupling Rules, Phase-Space Coordinates, Attractor Topology, Cultural Metadata, Living Speaker Index, Memorial Status | same six names | unchanged |
| status column | absent | Specified or Theoretical per row | taken from the companion rendering, with sections 4 and 5 Theoretical |

## E4. Table rendering, 2026-12-13

The companion long-form treatment of this framework carries eleven tables for the same subject. Its
stored form holds no column definitions and no row structure: each table survives as two to ten
fixed-width text fragments in which adjacent columns are merged and words are cut mid-syllable, and a
section heading loses its end. One row of that rendering's `.aevGR` table reads, verbatim, "recur-"
joined to a following cell, and the African language-family figure carries a stitched word in place of
the continent's name. The tables in [MAP.md](MAP.md) and [AEVGR.md](AEVGR.md) are therefore the
corrected rendering, reconstructed from the paper's text layer and from the declaration cited below,
and they supersede that form.

One reconstruction is worth stating as a method, because a reader cannot check it from the clipped
output. In the clipped `.aevGR` table the status word appears at the end of each row's fragment, and
the row that loses its status is the one whose heading is cut at the page break; the header's own
title line reads "Component, Content, Status", which fixes the column order. Section 4 and section 5
are therefore Theoretical and the other six Specified.

## E5. No language-to-variant mapping is published, 2026-12-13

`grep -n "ACL-"` over the paper's text layer returns 0 hits. The paper's regional tables never assign
an ACL variant code to a language, and this record does not either: the nine variants and the
regional map are separate tables in [MAP.md](MAP.md). A table that pairs, say, Yoruba with a variant
code is inference, and where one appears in a draft it should be labelled as such.

## E6. Superseded mechanism names, 2026-12-12

The consensus mechanism of the framework's record layer is designated Proof-of-Coherence. Three names
appear across the estate's artefacts for it, and the two earlier ones are superseded against their own
dates rather than deleted. [aevov/aevcoin](https://github.com/aevov/aevcoin) carries the register.

## What is not an erratum

The paper's claim that the framework's canvas renders an archive in position space is not wrong in the
sense of a typo needing a corrected line; it states a capability ahead of the code. That is handled in
[STATUS.md](STATUS.md#the-three-statements-that-need-qualification-in-any-citation), which is the file
to cite alongside any use of those sentences.
