Title: One agentic step for SpaceAI, one giant leap for humankind.
Date: 2026-12-03
Category: SpaceAI
Tags: SpaceAI, Agentic AI, Juuri, Knowledge Graph, KG-RAG, SAR, SpaceTech, Kactii
Slug: one-agentic-step-for-spaceai-one-giant-leap-for-humankind
Status: Published
Cover: image/2026-12-03-one-agentic-step-for-spaceai-one-giant-leap-for-humankind/1796340683170-opt.jpg

![1796340683170](image/2026-12-03-one-agentic-step-for-spaceai-one-giant-leap-for-humankind/1796340683170-opt.jpg)

In 1969, Neil Armstrong's first step on the Moon was one person's small movement, and it changed what humanity believed was possible. Kactii's line borrows that idea on purpose. We believe the next leap in space will be made by small, dependable steps in software, not only by bigger rockets: AI agents that read the data, connect the dots and do the work that small space teams cannot keep up with.

Kactii started as an agentic AI company serving small and medium businesses across Canada, the USA, India and the Philippines. Today we are narrowing our product work to one frontier. Kactii's products are now built exclusively for SpaceAI. This article explains why, what we are building, and why we believe Kactii can be the GenAI partner that private space companies have been missing.

## Why Space Needs Agentic AI Now

Space is no longer only a government business. Private companies now design satellites, run launch services, sell Earth observation data and build ground stations. Many of them are young, lean and funded by early rounds. They have excellent engineers, but they rarely have a dedicated GenAI team.

At the same time, the data keeps growing. Every new satellite sends down more imagery, radar returns, telemetry and logs. Each source speaks its own format and its own vocabulary. A mission analyst can spend more time finding and joining data than actually understanding it.

General-purpose AI tools help, but they were built for everyone, which means they were built for no one in particular. A chatbot that writes emails well does not know what a polarisation channel is, why an orbit pass matters, or how a ground track relates to a land parcel. Space needs AI that understands space, and agents that can act on that understanding with care.

## Kactii's SpaceAI Focus

Inside Kactii we call our focus Trinity AI: the point where Space AI, Robo AI and GenAI meet. Kactii 4 Space (K4S) is the home for this work, with the tagline AgenticAI 4 Space.

The core team is small and hands-on: CSP, Sanjju and Ashwin, supported by on-demand researchers and a research team in the USA that is backing our SpaceTech research. We are not trying to build a giant platform that does everything. We are trying to build the parts that every space AI system quietly depends on.

That is the honest promise of K4S. We will not claim to replace a mission control centre. We will give your engineers tools that make their agents smarter, cheaper and easier to trust.

## The Nuts and Bolts Philosophy

A spacecraft is not one machine. It is thousands of parts, each simple enough to test, inspect and replace. We think agentic AI for space should be built the same way.

So instead of one closed, expensive platform, Kactii is building a toolbox of small, focused, open libraries. Each tool does one job well. Each can be dropped into an existing Python stack. Each can be read, tested and audited by the customer's own engineers.

This matters in space more than almost anywhere else. When an agent makes a decision about a satellite pass or an anomaly flag, someone must be able to ask why. Small, transparent tools make that question answerable. Big black boxes do not.

## Spotlight: Juuri

**Juuri**
Kactii's lightweight Knowledge Graph RAG library for Python, open on GitHub at github.com/kactlabs/juuri.

Juuri is a Finnish word meaning root, and that is exactly the role it plays in our SpaceAI toolbox. Every agent needs a memory of how things relate to each other. Juuri gives agents that memory as a knowledge graph, and lets them retrieve from it when they answer questions or plan actions.

General graph libraries are powerful, but they were not designed for Knowledge Graph RAG. Heavy graph databases can do the job, but they bring servers, licences and operating cost that a lean space startup may not want on day one. Juuri sits in between. It is light enough to run anywhere, free to use, and shaped specifically for retrieval-augmented generation over connected data.

For a space company, that means you can model satellites, sensors, passes, ground stations, targets and events as one connected graph. An agent can then follow the links: this image came from this sensor, on this pass, over this region, and matches these earlier observations. That chain of evidence is what turns an AI answer into an AI answer you can defend.

Juuri also has a long story behind it. The idea was born at TCE (Thiagarajar College of Engineering), Madurai, during CSP's second year: how could every student at a symposium be connected in one graph? It took 22 years for that idea to become a working Python library. Today it is the root on which the rest of our SpaceAI tools grow.

## juSAR and Knowledge Graph Research on SAR Data

**juSAR**
A planned library built on top of Juuri, dedicated only to SAR (Synthetic Aperture Radar) and satellite data.

SAR sees through clouds and works day and night, which makes it one of the most valuable data sources in Earth observation. It is also one of the hardest to work with. The data is complex, the metadata is dense, and the meaning of a single scene depends on many conditions around it.

Our research focuses on building knowledge graphs and ontologies for SAR data. An ontology gives the data a shared vocabulary: what a scene is, what a mode is, what a target is, and how they relate. Once that structure exists, agents can reason over SAR archives instead of searching them blindly.

We are also researching a new algorithm that works directly on this ontology. juSAR will be the place where that research becomes a tool other teams can use.

## The Rest of the Toolbox

Juuri is the root, but it is not the only part. Two more tools round out the early Kactii SpaceAI kit.

**Silta Hybrid AI**
A Python library that routes work between free or low-cost models and paid models, by default about 90% free and 10% paid, and fully configurable.

Space startups watch every dollar. Silta lets agents use cheaper models for routine work and save premium models for the steps that truly need them. Guardrails, throttling and prompt-injection detection are on by default, because an agent working near mission data should never be the weakest link.

**SpaceTech Evals**
An independent evaluation tool for AI agents and robots, built only for SpaceTech.

Before you trust an agent, you should be able to measure it. Our evaluation work aims to give space teams clear, repeatable benchmarks for how their AI systems perform on space-specific tasks, not on generic chatbot tests.

## Why Kactii Is the Better GenAI Partner for Private Space Companies

Many private space companies face the same choice. They can hire a full GenAI team, which is slow and expensive at an early stage. They can buy a large general AI platform, which rarely understands their domain. Or they can partner with a focused team that builds for space only. Kactii wants to be that third option.

**Space-only focus**
Our product work is exclusively for SpaceAI, so every feature we build is shaped by space problems.

**Open, inspectable tools**
Juuri, juSAR and Silta are libraries your engineers can read, test and own, not black boxes you rent.

**Lean by design**
Lightweight graphs and hybrid model routing keep compute and licence costs low for early-stage budgets.

**Research-backed**
Our SAR knowledge graph and ontology research, supported by a US research team, feeds directly into the tools we ship.

**Partner, not vendor**
We want to sit beside your engineers, build agents with them, and leave them stronger when the project ends.

For a space startup that has raised its first round, that combination means faster AI capability without a large AI headcount, and without locking the company into tools it cannot see inside.

## One Step at a Time

Armstrong's step worked because thousands of people had built, tested and trusted every part beneath his feet. Agentic AI for space will be no different. It will be built from small, reliable pieces that teams understand and trust.

That is the work Kactii has chosen. We are building the nuts and bolts, starting with Juuri at the root, and we are looking for private space companies who want a GenAI partner that speaks their language.

One agentic step for SpaceAI, one giant leap for humankind.