# The `.aevGR` format

`.aevGR` is the archive unit of Cultural Structural Resonance: one file per language, holding the
generative principles of that language's computational epistemology rather than a record of its
utterances. Designated 2026-12-13, version 1.0, by Babatope Afolabi (ORCID
[0009-0002-9146-2587](https://orcid.org/0009-0002-9146-2587)), WPWakanda LLC d/b/a Aevov
Corporation, CC BY 4.0. This document supersedes the section table in §2 of the 2026 paper
[where the two differ](#differences-from-the-2026-paper).

## The name is occupied by three structures

The extension `.aevGR` refers to three unrelated things inside the Aevov estate. This record
governs the first only, and the other two are named here so a reader who inspects the code does not
conclude that the language archive is a duplicate of them.

| Written | Structure | Defined in | Governed here |
|---|---|---|---|
| `.aevGR` | language resonance seed: eight sections, one archive per language | this repository, and §2 of the [2026 paper](https://github.com/aevov/auf-papers/raw/master/Cultural_Structural_Resonance.pdf) | yes |
| `.aevGR` | genetic-resonance agent envelope: oscillator phase, connection set, resonance history | the format registry in the estate's Rust workspace, which also records that its own reader does not open this extension | no |
| `.aevgr` | agentic evolution graph record: agent nodes, turn counts, topic lists, schema `AEVGR-v1.0` | the desktop agent-room export of the estate's lattice surfaces | no |

Two consequences follow. A file ending `.aevgr` produced by the estate today is an agent graph, not
a language archive. And no published tool reads or writes the language archive: the format is
specified, not implemented. [STATUS.md](STATUS.md) records what exists at each depth.

## The eight sections

Every `.aevGR` archive carries these eight sections in this order. The Status column says whether
the section's content is a defined field set (Specified) or a named dependency on a layer the
framework has not yet built (Theoretical). The 2026 paper prints the section list without a status
column; the assignments below are this record's designation.

| # | Section | Contents | Status |
|---|---|---|---|
| 1 | Header | language name, ISO 639-3 code, UNESCO endangerment status, speaker population, geographic coordinates, primary ACL variant class | Specified |
| 2 | Epistemology Class | the ACL glyph primitives the language is built from, drawn from the tonal, evidential, polysynthetic, spatial, temporal, kinship and cosmological classes | Specified |
| 3 | Coupling Rules | the language's own combinatorics: junction rules, harmony constraints, mutation rules, agreement systems | Specified |
| 4 | Phase-Space Coordinates | the language's position as an 8-dimensional Sentience Coordinates vector, and the mesh address derived from it | Theoretical |
| 5 | Attractor Topology | the minimal description from which the language's full resonance is recoverable | Theoretical |
| 6 | Cultural Metadata | ecological knowledge domains, kinship system type, temporal framework, spatial reference frame, cosmological structure | Specified |
| 7 | Living Speaker Index | the language's active coupling points, recorded so that no speaker is identified | Specified |
| 8 | Memorial Status | boolean. True means no living speaker community, and that the archive is held for reconstruction rather than active coupling | Specified |

Sections 1, 2, 3, 6, 7 and 8 are field sets a documentation team can fill today. Sections 4 and 5
name quantities the framework defines but has not built, so an archive may leave them empty and
carry the six specified sections without being malformed.

## Section fields

### 1 Header

Six fields, all required. `iso_639_3` is the external identifier the archive is keyed on, so a
language with several ISO codes (a dialect continuum, or a sign language with a national variety)
occupies several archives and the relation between them is recorded in Coupling Rules. `acl_variant`
is the primary ACL 3.0 tradition the language's glyph primitives are drawn from; where a tradition
has no formalised variant yet, the field names the nearest established one and the gap is stated in
Cultural Metadata rather than left blank.

| Field | Type | Source of the value |
|---|---|---|
| `name` | text | endonym first, exonym second |
| `iso_639_3` | 3-letter code | ISO 639-3 Registration Authority |
| `unesco_status` | enumerated | UNESCO World Atlas of Languages category |
| `speakers` | integer, with the census year | the cited survey, not an estimate |
| `coordinates` | lat/lon pair | the language's region of use |
| `acl_variant` | code from the nine established variants, or `none` | the ACL 3.0 variant inventory |

### 2 Epistemology Class

The set of glyph primitives, one entry per primitive, each naming the epistemological operation it
performs. The classes the framework recognises are tonal, evidential, polysynthetic, spatial,
temporal, kinship and cosmological. A language contributes to more than one class; Guugu Yimithirr
is a spatial-reference case with no egocentric terms, Matses is an evidentiality case with four
source categories, Pirahã is an evidentiality case with one.

### 3 Coupling Rules

How primitives combine: junction rules, harmony constraints, mutation rules, agreement systems. This
is the section that makes the archive generative rather than descriptive. A recording of a language
with its coupling rules can produce utterances no speaker has produced; a vocabulary list cannot.

### 4 Phase-Space Coordinates

The language's position in an 8-dimensional Sentience Coordinates vector space, and the address that
position yields in the mesh. The eight dimensions are the framework's Sentience Coordinate set, and
the framework's lattice surfaces carry that vector as node data. What is missing is the derivation
from an archive to a vector: no published method maps a language's Epistemology Class and Coupling
Rules sections onto the eight coordinates, so this section is Theoretical. The paper's abstract
states the target property, that a language seed is "a phase-addressed cognitive attractor
recoverable and rehydratable" through the mesh.

### 5 Attractor Topology

The minimal description from which the archive's full resonance can be recovered, plus the recovery
procedure's entry point. The paper names this a T3 seed recovered by rehydration. Both halves are
Theoretical: the estate's lifecycle has no rehydration phase. The four implemented phases are
genesis, coherence, sovereignty and dissolution, so a dormant archive's return to sovereignty is a
property of the specification and not of any running system.

### 6 Cultural Metadata

Ecological knowledge domains, kinship system type, temporal framework, spatial reference frame,
cosmological structure. This section is what distinguishes a CSR archive from a grammars database:
it records the domain knowledge the language carries, including knowledge held only in the language.

### 7 Living Speaker Index

Counts and routes of active coupling to speaker communities, recorded so that no individual is
identifiable from the archive. Coupling means a community that has authorised interaction with the
archive, not a person listed by name.

### 8 Memorial Status

Boolean. When true, the archive holds a language with no living speaker community: it is preserved
for reconstruction and is not a live coupling point. Ubykh is the framework's first memorial archive,
cited in the paper as "reconstruct from recordings" (extinct 1992, 84 consonants).

## What is not designated

The serialisation. This record designates the section list and the field set of sections 1 and 6. It
does not designate a byte layout, a container format, a MIME type or a filename rule, because the
framework has no writer for the format yet and a layout chosen now would be chosen without an
implementation to contradict it. A proposal for a serialisation is a draft against this record.

The rendering. The paper describes a `.aevGR` archive displayed as a spatial object in the Luci
Browser canvas, where structurally close languages sit near each other and extinct languages render
dimmer. That is a consumer of the format and is listed as unimplemented in
[STATUS.md](STATUS.md), not as part of the specification.

## Worked example

Values below are those published in the 2026 paper and in UNESCO and ISO records. The example shows
how a six-section archive looks before sections 4 and 5 exist; it is not a file any tool writes.

| Section | Ubykh (memorial) | Guugu Yimithirr (living, critical) |
|---|---|---|
| Header | `name: Ubykh`, `iso_639_3: uby`, `unesco_status: extinct`, `speakers: 0 (1992)`, `coordinates: 43.6N 39.7E`, `acl_variant: none` | `name: Guugu Yimithirr`, `iso_639_3: kky`, `unesco_status: endangered`, `speakers: ~100`, `coordinates: 15.5S 145.2E`, `acl_variant: none` |
| Epistemology Class | consonant-inventory case: 84 consonants, 2 vowels; the archive's primitives encode the articulatory space | spatial class: absolute cardinal reference only, no egocentric terms |
| Coupling Rules | reconstruct from the recorded corpus; the grammar is the reconstruction target | directional frame is a mandatory argument of spatial predicates |
| Phase-Space Coordinates | empty; section is Theoretical | empty; section is Theoretical |
| Attractor Topology | empty; section is Theoretical | empty; section is Theoretical |
| Cultural Metadata | Northwest Caucasian substrate, pastoral and maritime vocabulary lost with the community | Australian ecological and ceremonial knowledge carried in the register system |
| Living Speaker Index | empty by definition | the three remaining speaker communities, counted, unnamed |
| Memorial Status | true | false |

## Differences from the 2026 paper

| Item | Paper §2 | This record | Basis |
|---|---|---|---|
| Section 1 name | Header | Header | paper, retained |
| Section 1 fields | name, ISO 639-3, UNESCO status, speaker population, coordinates, primary ACL variant class | same six fields, typed | paper, plus types |
| Section 2 name | Epistemology Class | Epistemology Class | paper, retained |
| Status column | not printed | Specified or Theoretical per section | this record's designation |
| Section 4 and 5 status | described alongside the others, no distinction | Theoretical, with the missing derivation named | this record |
| Serialisation | not stated | explicitly not designated | this record |
| Expansion of the name | "Aevov Generative Resonance" | unchanged | paper, retained |
