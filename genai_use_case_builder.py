"""
GenAI Business Use Case Builder
================================
Author: Payal Jarviya
MBA Candidate | SKK GSB Seoul | AI & Business Analytics

What this does:
    Takes a company name, industry, and department as input.
    Outputs a structured consulting brief on where GenAI adds the most business value:
    - Top 3 high-impact use cases
    - Problem solved, recommended tools, estimated time to value
    - Implementation priority ranking
    - Key risks and success factors

Requirements:
    pip install openai python-dotenv

API Setup (choose one):
    Option A — OpenAI:
        Get key at: https://platform.openai.com (free $5 credit for new accounts)
        Set OPENAI_API_KEY in .env file or environment variable

    Option B — Google Gemini (free):
        Get key at: https://ai.google.dev
        Set GEMINI_API_KEY in .env file or environment variable

Usage:
    python genai_use_case_builder.py

    Or with arguments:
    python genai_use_case_builder.py --company "Emirates" --industry "Aviation" --department "Customer Experience"
"""

import os
import sys
import json
import argparse
from datetime import datetime
from pathlib import Path

# Load .env if present
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # dotenv optional


# ─── PROMPT TEMPLATE ──────────────────────────────────────────────────────────
SYSTEM_PROMPT = """You are a senior management consultant specializing in AI transformation strategy.
You help organizations identify where Generative AI can add the most business value.
Your analysis is practical, specific, and grounded in real business outcomes — not hype.
You avoid generic statements. Every recommendation is tied to a specific problem, tool, and measurable outcome.
Format your response using the exact JSON structure requested."""

def build_prompt(company, industry, department):
    return f"""
Analyze GenAI use cases for the following company and department:

Company: {company}
Industry: {industry}
Department: {department}

Provide a structured JSON consulting brief with this EXACT format:
{{
  "executive_summary": "2-3 sentences summarizing the biggest GenAI opportunity for this company/department",
  "use_cases": [
    {{
      "rank": 1,
      "title": "Name of use case (concise, business-outcome focused)",
      "problem_solved": "Specific problem or inefficiency this addresses",
      "how_it_works": "How GenAI solves it — specific mechanism, not generic",
      "recommended_tools": ["Tool 1", "Tool 2"],
      "time_to_value": "Estimated months to see measurable impact",
      "estimated_roi_indicator": "Qualitative or quantitative ROI signal",
      "implementation_complexity": "Low / Medium / High",
      "priority": "Quick Win / Strategic / Transformational"
    }},
    {{
      "rank": 2,
      ...
    }},
    {{
      "rank": 3,
      ...
    }}
  ],
  "key_risks": [
    "Risk 1",
    "Risk 2",
    "Risk 3"
  ],
  "success_factors": [
    "Factor 1",
    "Factor 2",
    "Factor 3"
  ],
  "analyst_note": "1-2 sentences from the consultant's perspective on what makes this company's GenAI situation unique or urgent"
}}

Return ONLY the JSON object. No markdown, no explanation outside the JSON.
"""


# ─── API CALLS ────────────────────────────────────────────────────────────────
def call_openai(company, industry, department):
    try:
        import openai
    except ImportError:
        print("  OpenAI not installed. Run: pip install openai")
        return None

    api_key = os.environ.get('OPENAI_API_KEY')
    if not api_key:
        print("  OPENAI_API_KEY not set. Add it to .env or export as environment variable.")
        return None

    client = openai.OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user",   "content": build_prompt(company, industry, department)}
        ],
        temperature=0.7,
        max_tokens=2000
    )
    return response.choices[0].message.content


def call_gemini(company, industry, department):
    try:
        import google.generativeai as genai
    except ImportError:
        print("  Google GenerativeAI not installed. Run: pip install google-generativeai")
        return None

    api_key = os.environ.get('GEMINI_API_KEY')
    if not api_key:
        print("  GEMINI_API_KEY not set. Add it to .env or export as environment variable.")
        return None

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-pro')
    full_prompt = SYSTEM_PROMPT + "\n\n" + build_prompt(company, industry, department)
    response = model.generate_content(full_prompt)
    return response.text


# ─── PARSE & FORMAT OUTPUT ────────────────────────────────────────────────────
def parse_response(raw_response):
    """Parse JSON from LLM response, handling markdown fences if present."""
    text = raw_response.strip()
    if '```json' in text:
        text = text.split('```json')[1].split('```')[0].strip()
    elif '```' in text:
        text = text.split('```')[1].split('```')[0].strip()
    return json.loads(text)


def format_brief(data, company, industry, department):
    """Format the JSON response as a clean consulting brief."""
    width = 70
    divider = '─' * width
    thick   = '═' * width

    lines = []
    lines.append(thick)
    lines.append(f"  GENAI BUSINESS USE CASE BRIEF")
    lines.append(f"  {company}  |  {industry}  |  {department}")
    lines.append(f"  Generated: {datetime.now().strftime('%B %d, %Y')}")
    lines.append(thick)

    lines.append(f"\n  EXECUTIVE SUMMARY")
    lines.append(divider)
    # Word-wrap executive summary
    summary = data.get('executive_summary', '')
    words = summary.split()
    line = '  '
    for word in words:
        if len(line) + len(word) > 68:
            lines.append(line)
            line = '  ' + word + ' '
        else:
            line += word + ' '
    lines.append(line.rstrip())

    lines.append(f"\n  USE CASE RECOMMENDATIONS")
    lines.append(divider)

    for uc in data.get('use_cases', []):
        priority_icon = {'Quick Win': '⚡', 'Strategic': '🎯', 'Transformational': '🚀'}.get(uc.get('priority', ''), '•')
        lines.append(f"\n  [{uc.get('rank', '?')}] {uc.get('title', '')}  {priority_icon} {uc.get('priority', '')}")
        lines.append(f"  {'─'*60}")
        lines.append(f"  Problem:       {uc.get('problem_solved', '')}")
        lines.append(f"  How it works:  {uc.get('how_it_works', '')}")
        tools = ', '.join(uc.get('recommended_tools', []))
        lines.append(f"  Tools:         {tools}")
        lines.append(f"  Time to value: {uc.get('time_to_value', '')}")
        lines.append(f"  ROI signal:    {uc.get('estimated_roi_indicator', '')}")
        lines.append(f"  Complexity:    {uc.get('implementation_complexity', '')}")

    lines.append(f"\n  KEY RISKS")
    lines.append(divider)
    for risk in data.get('key_risks', []):
        lines.append(f"  • {risk}")

    lines.append(f"\n  SUCCESS FACTORS")
    lines.append(divider)
    for factor in data.get('success_factors', []):
        lines.append(f"  • {factor}")

    if data.get('analyst_note'):
        lines.append(f"\n  ANALYST NOTE")
        lines.append(divider)
        lines.append(f"  {data['analyst_note']}")

    lines.append(f"\n{thick}")
    lines.append(f"  Analyst: Payal Jarviya | MBA Candidate, SKK GSB Seoul")
    lines.append(f"  linkedin.com/in/payal-jarviya | payaljarviya.github.io")
    lines.append(thick)

    return '\n'.join(lines)


def save_output(brief_text, company, data):
    """Save the brief to a text file and JSON file."""
    os.makedirs('output', exist_ok=True)
    safe_name = company.replace(' ', '_').replace('/', '-').lower()
    timestamp = datetime.now().strftime('%Y%m%d_%H%M')

    txt_path  = f'output/{safe_name}_{timestamp}.txt'
    json_path = f'output/{safe_name}_{timestamp}.json'

    with open(txt_path, 'w', encoding='utf-8') as f:
        f.write(brief_text)

    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)

    return txt_path, json_path


# ─── MAIN ─────────────────────────────────────────────────────────────────────
def run(company, industry, department, provider='openai'):
    print(f"\n  Generating GenAI use case brief for:")
    print(f"  Company: {company}  |  Industry: {industry}  |  Dept: {department}")
    print(f"  Provider: {provider}")
    print(f"  {'─'*50}")

    raw = None
    if provider == 'gemini':
        raw = call_gemini(company, industry, department)
    else:
        raw = call_openai(company, industry, department)

    if not raw:
        print("  ERROR: Could not get response from API.")
        return None, None

    try:
        data = parse_response(raw)
    except json.JSONDecodeError as e:
        print(f"  ERROR parsing JSON response: {e}")
        print(f"  Raw response:\n{raw[:500]}")
        return None, None

    brief = format_brief(data, company, industry, department)
    print(brief)

    txt_path, json_path = save_output(brief, company, data)
    print(f"\n  Brief saved:  {txt_path}")
    print(f"  JSON saved:   {json_path}")
    return brief, data


# ─── SAMPLE OUTPUTS (for README / LinkedIn — no API key needed) ───────────────
SAMPLE_OUTPUTS = {
    "Emirates | Aviation | Customer Experience": {
        "executive_summary": "Emirates has a significant opportunity to deploy GenAI across its customer-facing operations to reduce contact center load, personalize the travel experience at scale, and accelerate disruption management — areas where the airline's high-value customer base demands speed and personalization that current systems cannot deliver consistently.",
        "use_cases": [
            {
                "rank": 1, "title": "AI-Powered Disruption Management Assistant",
                "problem_solved": "During flight delays and cancellations, Emirates handles thousands of simultaneous rebooking requests, causing long queues and inconsistent customer treatment",
                "how_it_works": "LLM-powered agent automatically generates personalized rebooking options, compensation offers, and hotel vouchers based on customer tier, disruption severity, and real-time availability — handling 80%+ of cases without human agent",
                "recommended_tools": ["GPT-4 / Azure OpenAI", "Emirates Skywards API", "Amadeus GDS integration"],
                "time_to_value": "4–6 months", "estimated_roi_indicator": "30–40% reduction in contact center load during disruption events; improved NPS on disruption handling",
                "implementation_complexity": "Medium", "priority": "Quick Win"
            },
            {
                "rank": 2, "title": "Hyper-Personalized In-Flight Experience Curator",
                "problem_solved": "Emirates' premium positioning requires personalization at scale — but current in-flight entertainment and meal recommendations are largely static",
                "how_it_works": "GenAI model trained on customer preferences, past flight behavior, dietary profiles, and destination generates individualized pre-flight content and dining recommendations, delivered via app and cabin crew briefings",
                "recommended_tools": ["GPT-4 fine-tuning", "Salesforce Personalization", "Emirates App"],
                "time_to_value": "6–9 months", "estimated_roi_indicator": "Increase in ancillary revenue per premium passenger; measurable NPS improvement in J/F class",
                "implementation_complexity": "High", "priority": "Strategic"
            },
            {
                "rank": 3, "title": "Automated Regulatory Compliance Summarizer",
                "problem_solved": "Aviation compliance documentation (ICAO, IATA, national regulators) runs to thousands of pages and changes frequently — cabin crew and ground staff need rapid access to relevant rules",
                "how_it_works": "RAG (Retrieval-Augmented Generation) system allows staff to ask plain-language questions about regulations and get accurate, cited answers pulled from official documentation",
                "recommended_tools": ["Azure OpenAI + Cognitive Search", "LangChain RAG pipeline"],
                "time_to_value": "3–4 months", "estimated_roi_indicator": "Reduction in compliance training time; fewer regulatory queries escalated to legal/compliance teams",
                "implementation_complexity": "Low", "priority": "Quick Win"
            }
        ],
        "key_risks": [
            "Customer trust: high-value passengers may resist AI-generated interactions — must maintain seamless human escalation paths",
            "Data privacy: personalization requires deep customer data integration across loyalty, booking, and preference systems — GDPR/UAE data law compliance required",
            "Model accuracy on aviation-specific content: generic LLMs hallucinate on regulatory and technical content — RAG architecture essential"
        ],
        "success_factors": [
            "Start with internally-facing tools (compliance assistant) before customer-facing deployments to build trust and refine model",
            "Skywards loyalty data is a competitive moat — the richness of preference data will determine differentiation vs. other carriers deploying similar LLMs",
            "Executive sponsorship needed from both technology and customer experience leadership to avoid siloed pilots that never scale"
        ],
        "analyst_note": "Emirates is uniquely positioned to lead GenAI adoption in premium aviation because it combines high-value customer expectations, rich loyalty data, and the financial capacity to invest — the question is not whether to adopt, but which use cases to sequence first to avoid change fatigue."
    }
}


def print_sample():
    print("\n" + "="*70)
    print("  SAMPLE OUTPUT — Emirates | Aviation | Customer Experience")
    print("  (Generated without API key for demonstration)")
    print("="*70)

    data = SAMPLE_OUTPUTS["Emirates | Aviation | Customer Experience"]
    brief = format_brief(data, "Emirates", "Aviation", "Customer Experience")
    print(brief)

    os.makedirs('output', exist_ok=True)
    with open('output/sample_emirates_aviation.txt', 'w', encoding='utf-8') as f:
        f.write(brief)
    print("\n  Sample saved: output/sample_emirates_aviation.txt")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='GenAI Business Use Case Builder')
    parser.add_argument('--company',    type=str, default='')
    parser.add_argument('--industry',   type=str, default='')
    parser.add_argument('--department', type=str, default='')
    parser.add_argument('--provider',   type=str, default='openai', choices=['openai', 'gemini'])
    parser.add_argument('--sample',     action='store_true', help='Show sample output without API key')
    args = parser.parse_args()

    if args.sample or (not args.company and not os.environ.get('OPENAI_API_KEY') and not os.environ.get('GEMINI_API_KEY')):
        print("\n  No API key detected. Showing sample output...")
        print("  To run with a real company: set OPENAI_API_KEY or GEMINI_API_KEY in .env")
        print("  Then run: python genai_use_case_builder.py --company 'Grab' --industry 'Super App' --department 'Operations'\n")
        print_sample()
    else:
        company    = args.company    or input("  Company name: ").strip()
        industry   = args.industry   or input("  Industry: ").strip()
        department = args.department or input("  Department: ").strip()
        run(company, industry, department, provider=args.provider)
