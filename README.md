# GenAI Business Use Case Builder

**What it does:** Input a company, industry, and department. Get a structured consulting brief on where GenAI adds the most business value — complete with prioritized use cases, recommended tools, time-to-value estimates, and key risks.

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat&logo=python&logoColor=white)](https://python.org)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--3.5%2F4-412991?style=flat&logo=openai&logoColor=white)](https://platform.openai.com)
[![Gemini](https://img.shields.io/badge/Google-Gemini-4285F4?style=flat&logo=google&logoColor=white)](https://ai.google.dev)

---

## Sample Output — Emirates | Aviation | Customer Experience

```
══════════════════════════════════════════════════════════════════════
  GENAI BUSINESS USE CASE BRIEF
  Emirates  |  Aviation  |  Customer Experience
══════════════════════════════════════════════════════════════════════

  EXECUTIVE SUMMARY
  ──────────────────────────────────────────────────────────────────
  Emirates has a significant opportunity to deploy GenAI across
  its customer-facing operations to reduce contact center load,
  personalize the travel experience at scale, and accelerate
  disruption management — areas where the airline's high-value
  customer base demands speed and personalization that current
  systems cannot deliver consistently.

  USE CASE RECOMMENDATIONS
  ──────────────────────────────────────────────────────────────────

  [1] AI-Powered Disruption Management Assistant  ⚡ Quick Win
  ──────────────────────────────────────────────────────────────
  Problem:       During flight delays and cancellations, Emirates
                 handles thousands of simultaneous rebooking requests,
                 causing long queues and inconsistent customer treatment
  How it works:  LLM-powered agent automatically generates personalized
                 rebooking options and compensation offers based on
                 customer tier, disruption severity, and real-time
                 availability — handling 80%+ of cases without a human
  Tools:         GPT-4 / Azure OpenAI, Emirates Skywards API,
                 Amadeus GDS integration
  Time to value: 4–6 months
  ROI signal:    30–40% reduction in contact center load during
                 disruption events; improved NPS on disruption handling
  Complexity:    Medium

  [2] Hyper-Personalized In-Flight Experience Curator  🎯 Strategic
  ...

  KEY RISKS
  ──────────────────────────────────────────────────────────────────
  • Customer trust: high-value passengers may resist AI interactions
  • Data privacy: personalization requires deep data integration
  • Model accuracy on aviation-specific content requires RAG architecture

══════════════════════════════════════════════════════════════════════
```

---

## How to Use

### Option 1 — Run sample output (no API key needed)
```bash
python genai_use_case_builder.py --sample
```
Shows a pre-built Emirates aviation brief. Good for README/portfolio demo.

### Option 2 — Run with OpenAI API
```bash
pip install openai python-dotenv
echo "OPENAI_API_KEY=sk-your-key-here" > .env
python genai_use_case_builder.py --company "Grab" --industry "Super App" --department "Operations"
```

### Option 3 — Run with Google Gemini (free)
```bash
pip install google-generativeai python-dotenv
echo "GEMINI_API_KEY=your-key-here" > .env
python genai_use_case_builder.py --company "Samsung" --industry "Consumer Electronics" --department "Supply Chain" --provider gemini
```

### Interactive mode
```bash
python genai_use_case_builder.py
# Prompts for company, industry, department
```

---

## Companies Analyzed

| Company | Industry | Department | Key Finding |
|---------|----------|------------|-------------|
| Emirates | Aviation | Customer Experience | AI disruption management → 30-40% contact center load reduction |
| *[Run it for Grab]* | Super App | Operations | *[Generate your own]* |
| *[Run it for Unilever]* | FMCG | Marketing | *[Generate your own]* |
| *[Run it for Samsung]* | Consumer Electronics | Supply Chain | *[Generate your own]* |

---

## Why I Built This

GenAI is generating enormous noise in the enterprise — but most companies struggle to move from "we should do something with AI" to "here are the 3 highest-value use cases for our specific context, ranked by implementation complexity and ROI."

This tool applies a consulting framework to that problem: it structures the analysis the same way a McKinsey or BCG AI transformation engagement would — specific problems, specific tools, specific outcomes, ranked by priority.

It's also a practical demonstration that GenAI itself is most valuable when applied to **structured reasoning problems** (use case prioritization, root cause analysis, competitive strategy) — not just text generation.

---

## Output Structure

Each brief includes:

| Field | Description |
|-------|-------------|
| Executive Summary | 2-3 sentence top-line assessment |
| Use Case #1–3 | Ranked by priority + ROI |
| Problem Solved | Specific inefficiency being addressed |
| How It Works | Mechanism, not marketing |
| Recommended Tools | Specific platforms (GPT-4, LangChain, Azure OpenAI, etc.) |
| Time to Value | Estimated months to measurable impact |
| ROI Indicator | Qualitative or quantitative signal |
| Implementation Complexity | Low / Medium / High |
| Key Risks | 3 risks specific to this company/context |
| Success Factors | What needs to be true for this to work |
| Analyst Note | Unique insight on this company's AI situation |

---

## Tools Used

`Python 3.8+` · `OpenAI API` or `Google Gemini API` · `python-dotenv`

---

## About

**Payal Jarviya** | MBA Candidate, SKK GSB Seoul (AI & Business Analytics)
Oracle Cloud AI Certified · 4 years Enterprise Consulting @ NTT DATA

🔗 [LinkedIn](https://www.linkedin.com/in/payal-jarviya/) · [Portfolio](https://payaljarviya.github.io) · [GitHub](https://github.com/payaljarviya)

---

## LinkedIn Post Hook

> I built a GenAI use case analyzer: you input a company + department, and it outputs a structured consulting brief — prioritized use cases, recommended tools, time to value, and key risks.
>
> I ran it for Emirates (aviation, customer experience). The #1 quick win: an AI-powered disruption management assistant that handles rebooking and compensation automatically, with a projected 30–40% reduction in contact center load during disruption events.
>
> The #2 strategic play is more interesting...
>
> [Full output in comments]
