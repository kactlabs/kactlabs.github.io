Title: Jev vs Drex vs Laya: Choosing the Right "System One" Decision Model for Your AI Stack
Date: 2026-11-15
Category: GenAI
Tags: Decision Models, System One AI, Jev, Drex, Laya, Classification, Agentic AI
Slug: jev-drex-laya-decision-model-comparison
Status: Published
Cover: image/2026-11-15-jev-drex-laya-decision-model-comparison/1795978086276-opt.jpg

![1795978086276](image/2026-11-15-jev-drex-laya-decision-model-comparison/1795978086276-opt.jpg)

Not every AI task needs a chatbot. When you're routing a support ticket, flagging a phishing email or deciding whether a message is a refund request, you don't need a paragraph of prose. You need a decision, fast, with a confidence score attached.

That's the job of a new category of AI called System One decision models. The name echoes the fast, intuitive "System 1" thinking from psychology. Three models now lead this space: Jev, Drex and Laya. They solve the same problem in very different ways, and choosing the wrong one can cost you accuracy, money or control.

## What Is a System One Decision Model?

A System One model is a lightweight, non-generative model. It reads a piece of text, called the state, along with a set of typed questions. In a single forward pass it returns a typed answer with a calibrated probability for each option. It never generates free-form text, so there is nothing to parse and nothing to hallucinate into a paragraph.

All three models support the same three question types:

| Question type | What it does | Example |
|---|---|---|
| **Choice** | Picks one option from a list | Which department should handle this ticket? |
| **Noul** | Yes/no check that returns the probability a statement is true | "This email is phishing." |
| **Score** | Places something on an ordered scale | Customer frustration from 0 to 2 |

All three also share the same API protocol (`POST /v1/systemone`). Switching between them is closer to changing a setting than rewriting your app.

### Why the Probabilities Matter

Because every answer carries a calibrated probability, your application can act on the confidence instead of trusting every verdict:

- **Automate** when the probability clears a threshold you set.
- **Defer or escalate** to a human or a larger LLM when it doesn't.
- **Audit** decisions later, since each one is a typed, structured record.

This is the main reason System One models fit inside agent harnesses. A harness can replace a free-form LLM judgment with a structured verdict at points such as finding adjudication, severity recalibration, agent pruning and confirmation loops. One research paper formalized exactly these four decision points for an autonomous penetration-testing agent.

## Where System One Models Fit

| Use case | Typical question | Question type |
|---|---|---|
| Support routing | Which team owns this ticket? | Choice |
| Security triage | Is this email phishing? | Noul |
| Sentiment and escalation | How frustrated is this customer? | Score |
| Intent detection | Is this message a refund request? | Noul |
| LLM-as-a-judge | Is this answer helpful, on a 0 to 4 scale? | Score |

Early research points to a real advantage on the last row. One 2026 paper found several System-1 judges better calibrated than every generative judge it tested (expected calibration error 0.019 to 0.031, against 0.038 to 0.087). Their scores also correlated more strongly with human helpfulness ratings, up to 0.50 against 0.43 to 0.44.

## Meet the Contenders

**Jev by TypeSafe AI**
A closed, hosted model launched in early access in mid-September 2026. The current version is 1.13, with 1.14 in preview. It's available through TypeSafe's API and OpenRouter. The family also includes Jev-Ultrafast, a variant optimized for the browser.

**Drex by Nace**
Version 2.0 comes with open weights under the Open RAIL-M licence, which carries use restrictions and isn't OSI open source. It's built on a Qwen3.6-35B-A3B mixture-of-experts architecture with 35B total parameters and about 3B active. You can use it hosted or self-hosted.

**Laya by ConvAI Innovations**
Released on 18 September 2026 by Nandakishor Mukkunnoth of ConvAI Innovations in Kerala, India. It's fully open source under Apache 2.0 and built on small encoder models: ModernBERT-large (421M parameters) and mmBERT-base (322M). It is multilingual, covering 100+ languages, and its model card lists a single forward pass of about 33 ms.

## Head-to-Head Comparison

| | Jev | Drex | Laya |
|---|---|---|---|
| **Maker** | TypeSafe AI | Nace | ConvAI Innovations |
| **Access** | Closed, hosted (TypeSafe API, OpenRouter) | Open weights (Open RAIL-M), hosted or self-hosted | Fully open source (Apache 2.0) |
| **Architecture** | Not published | Qwen3.6-35B-A3B MoE, 35B total, about 3B active | ModernBERT-large (421M), mmBERT-base (322M) |
| **Speed** | 236 to 316 ms p50 (independent tests) | About 25 requests/s per H100 (Nace) | 33 to 40 ms on T4 GPU (vendor), 193 to 464 ms on CPU |
| **Context window** | 64K tokens, or 262K with a long-context header | 128K hosted, 16K default self-hosted | 512 tokens (English), 1,024 generally, up to 8K multilingual |
| **Self-hosting** | No | Yes | Yes, including CPU |

### Speed

Laya is the sprinter at 33 to 40 ms on a T4 GPU (vendor figures), and it can even run on CPU at 193 to 464 ms. Jev measured 236 to 316 ms p50 in independent tests. Nace reports Drex at about 25 requests per second per H100. These numbers come from different sources and hardware, so compare them as rough guides and benchmark on your own traffic.

### Context Window

Jev handles 64K tokens per request, or 262K with a long-context header. Drex offers 128K hosted, with self-hosting defaulting to 16K. Laya is the smallest: 512 tokens in English, 1,024 generally and up to 8K multilingual. For long documents such as contracts or full email threads, Laya will need chunking.

### Out-of-the-Box Accuracy

Jev is the zero-shot leader, scoring 79.2% across all 77 labels of the Banking77 benchmark. A paired, self-audited evaluation of System-1 models for agent harnesses also reported Jev significantly more accurate on 9 of 11 decision points, by 10.8 to 46.0 percentage points.

Treat these numbers with care. A separate evaluation of System One models for agent security decisions states that it remains unclear whether their probabilities support reliable automated security decisions. Test on your own labels before you trust any model with an automated action.
