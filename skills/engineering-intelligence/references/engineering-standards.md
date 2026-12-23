# Engineering Standards and Specification Registry

Load when a project requires formal standards, assurance, regulated controls, interoperability, or a documented engineering process.

## Standards are scoped requirements, not decorations

Before citing a standard:
1. Verify official publisher, exact designation, edition/revision, publication status, and current status.
2. Read official scope and determine applicability to product, lifecycle, jurisdiction, and contract.
3. Distinguish normative requirements (shall) from recommendations (should) and informative guidance.
4. Cite exact clauses only after reading them; never invent clause numbers.
5. Record applicability, tailoring, evidence artifact, owner, and verification date.
6. If the full standard is inaccessible, state that clause-level conformance is not verified.

## Candidate standards

| Publisher | Candidate reference | Typical use | Verification requirement |
|---|---|---|---|
| ISO/IEC/IEEE | 12207 | Software life-cycle processes | Verify edition, scope, applicability |
| ISO/IEC/IEEE | 15288 | System life-cycle processes | Verify system and lifecycle scope |
| ISO/IEC/IEEE | 42010 | Architecture description | Verify current edition and conformance |
| ISO/IEC | 25010 | Product quality model | Verify edition and characteristics used |
| ISO/IEC/IEEE | 29148 | Requirements engineering | Verify current edition and process scope |
| IEEE | 1016 | Software design descriptions | Verify edition and document scope |
| IETF | RFC series | Internet protocols/specifications | Check RFC status: Standards Track, Informational, Historic, etc. |
| W3C | Recommendations and standards-track work | Web interoperability | Verify publication and implementation status |
| NIST | SP publications and frameworks | Security, privacy, AI risk, secure development | Verify final vs draft, revision, applicability |
| OWASP | Top 10, ASVS, API Security, testing guidance | Application security | Verify release/version and normative status |
| CNCF / OpenTelemetry | Specifications and project docs | Cloud-native interoperability and telemetry | Distinguish normative specification from project docs |

## Conformance mapping

| Requirement / clause | Applies? | Rationale | Control | Evidence | Owner | Status |
|---|---|---|---|---|---|---|

Use APPLICABLE, NOT APPLICABLE, PARTIAL, VERIFIED, GAP, or NOT ASSESSED.

A standard's existence does not prove system conformance. A vendor certification does not prove every deployment is covered. Drafts are not final standards. Standards may be copyrighted; link to official sources and avoid reproducing protected text. Formal compliance requires qualified review and authoritative licensed text.
