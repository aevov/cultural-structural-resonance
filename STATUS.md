# What is built and what is specified

This file states the implementation depth behind every claim the framework makes about language
preservation. It exists because the framework's own papers state some properties as delivered that
the code does not yet deliver, and a reader of the format specification needs to know which is which
before citing it.

Designated 2026-12-13. Each verdict was read against a surface on 2026-12-12 or 2026-12-13. The
words used are:

| Verdict | Meaning |
|---|---|
| published | the statement exists in a dated public artefact |
| specified | the field set or rule is defined here, and nothing writes it yet |
| implemented as data | the quantity exists as a field in running code, with the values named |
| implemented in code | a branch executes the behaviour |
| no implementation path | no branch, threshold or authorisation route executes the behaviour |
| derived | a number produced by arithmetic on a stated model, not a measurement |

## The register

| Claim | Verdict | Basis read |
|---|---|---|
| `.aevGR` is the framework's language-preservation archive format, named "Aevov Generative Resonance" and dated 2026 | published, specified | §2 of the paper in [aevov/auf-papers](https://github.com/aevov/auf-papers), and [AEVGR.md](AEVGR.md) |
| Eight sections, six of them fillable today | specified | [AEVGR.md](AEVGR.md#the-eight-sections) |
| The extension `.aevGR` already denotes two unrelated structures in the estate's own code | implemented as data, in both cases | the Rust format registry lists a `.aevGR` envelope its reader declines to open; the desktop agent-room export writes `AEVGR-v1.0` JSON, an agent graph with turn counts and topics. Neither carries an ISO 639-3, UNESCO, coordinate or coupling-rule field |
| The archive depends on an 8-dimensional Sentience Coordinates vector | implemented as data | the estate's lattice surfaces define an eight-dimensional Sentience Coordinate set per node, with the eight dimensions named and a lock test that counts matched dimensions |
| A language archive can be written by a documentation team today | specified, six sections | sections 1, 2, 3, 6, 7 and 8 have field sets; sections 4 and 5 are empty until the derivation exists |
| Nine foundational language traditions are formalised as native ACL variants at 85–90% completion | published | the [LBM Definition Declaration](https://github.com/aevov/Afolabi-LBM-170S-Lattice/blob/main/LBM_Definition_Declaration%20latest.html) and [aevov/acl-3.0](https://github.com/aevov/acl-3.0), which carry the nine variant codes |
| 8,324 documented languages, roughly 7,000 in active use, 2,500 endangered, one lost every two weeks | published | the paper's abstract, citing the UNESCO World Atlas of Languages |
| 7,000 languages give 49,000,000 coherence channels | derived | 7,000 squared, under the framework's claim that every pair of traditions forms one coupling channel. It is not a measured channel count and no mesh runs 7,000 archives |
| Five priority tiers, about 150 Tier-1 seeds immediately and about 7,000 living plus 300 memorial by 2030 | published | §4 of the paper; the tier arithmetic is reproduced in [MAP.md](MAP.md#priority-tiers) |
| A `.aevGR` archive renders as a spatial object, with structurally close languages placed near each other and extinct archives rendered dimmer | no implementation path | the canvas groups vault files by a substring of the filename. It does not read archive content and computes no position from a language's structure |
| The archive of a dormant language can be rehydrated and return to active coupling | no implementation path | the rehydration step is the fifth phase of the framework's lifecycle text; the executed lifecycle in the shipped surfaces has four phases with numeric thresholds, and the fifth has neither a threshold nor a branch |
| No government can delete a `.aevGR` archive, because the archive persists independently of any political arrangement | claimed for the protocol as specified, not as running | the durability depends on the timestamping record, and that record has no transaction authorisation path at its current depth. See [aevov/aevcoin](https://github.com/aevov/aevcoin) for the record's status |
| The framework's archival addressing scheme gives every claim a coordinate in the published record | specified | the Odù address space is described at concept level in [MAP.md](MAP.md); the addressing artefact itself is not published by this repository |
| The CSR initiative is resourced at the same priority as the protein-fold programme and the mesh deployment | published, unauditable | the paper states it; no budget, staff list or contract is published anywhere in the estate |

## The three statements that need qualification in any citation

1. "The `.aevGR` format is specified. The Luci Browser Nara Canvas is implemented." Both halves are
   true of different objects and the sentence joins them as if one depended on the other. The format
   is specified by [AEVGR.md](AEVGR.md). The canvas is implemented as a file browser that categorises
   by filename. Neither half supports a claim that a language archive renders in position space.

2. "The `.aevGR` seed remains alive in the mesh and is recoverable via rehydration." The recovery
   step is the mechanism the whole "dormant, not dead" argument rests on. Its phase has no threshold
   and no branch, so the property belongs to the specification of the lifecycle and not to its
   behaviour. An archive written today is recoverable only in the sense that its bytes are readable.

3. "No country left behind" and "no government can delete a `.aevGR` archive" are the framework's
   preservation commitments. The first is a scope statement about the programme's coverage, and the
   tier plan in [MAP.md](MAP.md) is the part of it that can be checked. The second is a durability
   claim about a record layer whose write path is not yet authorised. Quote both as targets, with
   this file attached.

## What would move a row

| To move | Required |
|---|---|
| canvas rendering from no path to specified | a published mapping from an archive's Epistemology Class and Coupling Rules sections to a two-dimensional position |
| rehydration from no path to implemented | a fifth lifecycle phase with a threshold and a branch, plus a recovery run recorded against an archive |
| durability from protocol to running | an authorised transaction in the record layer, timestamped, with its digest published |
| channel count from derived to measured | a mesh with N archives and a measured count of distinct coupling channels, reported against N squared |
| resourcing from published to auditable | a published partner list with dates, or a fieldwork log per Tier-1 archive |
