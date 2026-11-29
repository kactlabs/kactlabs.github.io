Title: Why Juuri Reads the Cancer Record That Palantir Only Stores
Date: 2026-11-28
Category: Healthcare AI
Tags: Juuri, Knowledge Graph, KG-RAG, Palantir, Cancer 360, Oncology, NHS
Slug: juuri-vs-palantir-cancer-360
Status: Published
Cover: image/2026-11-28-juuri-vs-palantir-cancer-360/1795921917523-opt.jpg

![1795921917523](image/2026-11-28-juuri-vs-palantir-cancer-360/1795921917523-opt.jpg)

The NHS put its cancer data strategy on Palantir. Cancer 360 runs on the Federated Data Platform, and Cancer 360 was designed to bring cancer patients' data from disparate spreadsheets and electronic health records into a central system, helping health professionals prioritize treatment. Uptake has been the problem: official figures put Cancer 360's uptake at just five or six trusts.

The cause isn't money or engineering talent. It's architecture. Palantir built a world-class system for organising structured data. A cancer patient's story, though, is mostly unstructured: free-text pathology reports, clinic letters, radiology impressions and MDT notes. Juuri is a Python knowledge-graph library built for that unstructured layer.

## The Core Difference

**Palantir: object-first**
Foundry models the world as Ontology objects (Patient, Referral, Appointment) linked together and fed by data pipelines. It works best when the data already arrives in rows and columns.

**Juuri: fact-first**
Juuri models the world as typed subject–predicate–object triples, extracted from text, checked against a schema and tagged with provenance. It works best when the truth is buried in sentences.

A Foundry dashboard can tell a clinician that a patient is on day 48 of the 62-day pathway. Juuri can tell them why: the PET scan hasn't been reported, so staging can't be confirmed, so the MDT can't decide on treatment. And it can point to the sentence in the referral letter that shows this.

## How Juuri Handles a Cancer Record

**Ingestion**
Reports are chunked and passed to a local LLM (via Ollama), which extracts JSON triples. "Invasive ductal carcinoma, grade 3, HER2 positive" becomes three separate facts about Tumour_P001.

**Provenance on every fact**
Each triple records its source document, location and timestamp, so every fact can be audited back to the exact sentence it came from.

**Schema validation**
An oncology schema sets domain and range rules: `stagedAs` must link a Tumour to a Stage, and `receivedTreatment` must link a Patient to a Treatment. Bad extractions are rejected before they reach the graph.

**Logical rules**

- *Transitive:* `blocks` chains a delayed scan → staging → MDT → treatment start.
- *Inverse:* `treatedBy` ↔ `treats` keeps clinician and patient views in sync.
- *Implies:* `hasBiomarker HER2+` flags eligibility for review.

**Conflict detection**
If one report says T2 and another says T3 for the same tumour, Juuri flags the conflict before the MDT meets.

**Entity resolution**
`sameAs` merges the same patient, tumour or drug written different ways across reports ("Herceptin", "trastuzumab").

**Temporal tracking**
Facts carry time metadata, so stage at diagnosis, restaging, response after each treatment cycle and the timing of adverse events stay in order.

## The Questions Palantir Can't Fully Answer

**Root-cause tracing**
"Why hasn't patient P001 started treatment?" Juuri follows `blocks` paths back to the real bottleneck and cites each step.

**Blast-radius analysis**
"The PET scanner is down for five days. Who is affected?" Juuri finds every patient with `waitingFor` PET and ranks them by how close they are to breaching the 62-day target.

**k-hop clinical context**
In one traversal: tumour → biomarkers → candidate therapies → the patient's comorbidities that contradict those therapies.

**Community detection**
Leiden or Louvain clustering finds groups of patients stuck at the same bottleneck, giving service managers system-level insight.

**Grounded LLM summaries**
Hybrid vector-graph retrieval assembles token-budgeted, cited context for the LLM. Grounding checks then compare the generated MDT summary against the graph, and any sentence without a supporting triple is flagged.

**Measurable retrieval quality**
Built-in metrics such as MRR and hit rate let teams prove retrieval accuracy, not just claim it.

## Technical Comparison

| Dimension                 | Palantir (Foundry / FDP / Cancer 360)      | Juuri                                            |
| ------------------------- | ------------------------------------------ | ------------------------------------------------ |
| Core data model           | Ontology objects and links                 | Typed SPO triples                                |
| Best input                | Structured EHR feeds, tables, spreadsheets | Unstructured reports, letters, notes             |
| Text extraction           | Bolt-on via AIP / LLM pipelines            | Native: chunking + LLM → JSON triples           |
| Provenance                | Dataset- and pipeline-level lineage        | Per-fact: source document and location           |
| Schema enforcement        | Object types and properties                | Domain/range, subclasses, logical rules          |
| Reasoning rules           | Logic written in pipelines or functions    | Built-in transitive, symmetric, inverse, implies |
| Conflict detection        | Custom build                               | Native                                           |
| Entity resolution         | Custom pipelines                           | Native `sameAs`                                |
| Root cause / blast radius | Dashboards and custom analysis             | Native path tracing                              |
| Graph analytics           | Limited, needs custom code                 | k-hop, Leiden/Louvain clustering                 |
| LLM grounding             | AIP on Ontology objects                    | Hybrid vector-graph retrieval + grounding checks |
| Retrieval evaluation      | Not exposed as standard                    | MRR, hit rate                                    |
| Temporal facts            | Time-series properties                     | Time metadata on every triple                    |
| LLM hosting               | Cloud AIP models                           | Local via Ollama; data stays on site             |
| Interoperability          | Proprietary platform                       | Turtle/OWL export, NetworkX conversion           |
| Licensing                 | Enterprise contract (FDP: £330M)          | Free, open Python library                        |
| Time to first value       | Platform onboarding programme              | `pip install`, run on a laptop                 |
| Lock-in                   | High                                       | None: open formats                               |

## Where Juuri Fits

Juuri isn't trying to replace a national data platform. Foundry handles bulk data integration and enterprise access control, and that work still has to happen. Juuri adds the intelligence layer that platform is missing: it reads what clinicians write, connects it into a reasoning graph and answers with evidence. It can run on the trust's own hardware next to whatever data system is already there.

**The Pitch in One Line**
Palantir organises cancer data. Juuri understands it.

**The Ask**
A 90-day pilot with one cancer team on one tumour site, measured on MDT preparation time, pathway delays caught early and conflicting records flagged.

---

The "Custom build" and "Limited" cells in the Palantir column describe what Foundry offers as standard. A reviewer from Palantir may say that AIP can do some of these with configuration, so stating it this way keeps the comparison defensible.
