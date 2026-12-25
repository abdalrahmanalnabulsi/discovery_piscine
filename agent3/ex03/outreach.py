"""
outreach.py
--------
Base script for Agentic 3x0 - Feed the Machine

This script:
  1. Loads your API key from the .env file
  2. Reads client profiles from clients.txt
  3. Sends each profile to the AI with your prompts
  4. Generates index.html with the generated emails

Unlike the previous scripts, this one passes real external data
to the AI automatically. You do not type context by hand.

Your only task: fill in the two sections marked below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 outreach.py
"""

import os
from html import escape
import re
import sys

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE    = 0.4   # Low enough for consistent tone, enough for natural writing
MAX_TOKENS     = 600   # Emails must be short: 5 to 8 lines

SCRIPT_DIR              = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE        = os.path.join(SCRIPT_DIR, "index.html")
HTML_EMAILS_PLACEHOLDER = "<!-- CLIENT_EMAILS -->"
HTML_UPDATED_PLACEHOLDER = "<!-- UPDATED_EMAILS -->"
CLIENTS_FILE            = os.path.join(SCRIPT_DIR, "clients.txt")


# ============================================================
# HTML template
# ============================================================

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Outreach Emails</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Sales Outreach</p>
            <h1 class="publication-name">Prospect Emails</h1>
            <p class="publication-tagline">Original vs. uncertainty-aware outreach</p>
        </div>
    </header>

    <main class="container">
        <div class="comparison">
            <section><h2 class="section-title">Original emails</h2>
                <div class="emails-list"><!-- CLIENT_EMAILS --></div>
            </section>
            <section><h2 class="section-title">Updated emails</h2>
                <div class="emails-list"><!-- UPDATED_EMAILS --></div>
            </section>
        </div>
    </main>

    <footer class="site-footer">
        <p>Agentic 3x0 &mdash; Feed the Machine &mdash; Discovery Piscine AI</p>
    </footer>


</body>
</html>
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not valid. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)
    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """
    Send a system prompt and a user prompt to the AI via Groq.
    Returns the response as a plain string.

    Temperature is intentionally low here (0.4).
    Sales emails need a consistent, professional tone.
    Creativity is less important than reliability.
    """
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Read client profiles from file
# ============================================================

def load_clients(filepath: str = CLIENTS_FILE) -> list:
    """
    Read client profiles from a text file.
    Profiles are separated by '---' on its own line.
    Returns a list of profile strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as outreach.py.")
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    clients = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            clients.append(clean)

    if not clients:
        print(f"  [ERROR] No client profiles found in '{filepath}'.")
        sys.exit(1)

    return clients


# ============================================================
# Generate index.html
# ============================================================

def render_emails(emails: list) -> str:
    cards = []
    for i, email in enumerate(emails, start=1):
        lines = "\n".join(f"<p>{escape(line.strip())}</p>"
                          for line in email.splitlines() if line.strip())
        cards.append(f'<div class="email-card"><div class="email-number">Client {i}</div>{lines}</div>')
    return "\n".join(cards) or '<p class="empty-state">Run outreach.py to generate emails.</p>'


def generate_html(original_emails: list, updated_emails: list,
                  html_file: str = HTML_OUTPUT_FILE) -> None:
    html = HTML_TEMPLATE.replace(HTML_EMAILS_PLACEHOLDER, render_emails(original_emails))
    html = html.replace(HTML_UPDATED_PLACEHOLDER, render_emails(updated_emails))
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"  {len(original_emails) + len(updated_emails)} emails written to '{html_file}'.")


# ============================================================
# YOUR PROMPTS
# ============================================================
#
# SYSTEM_PROMPT         Your sales persona and the rules the AI must follow.
#                       Include the "never invent data" constraint here.
#
# USER_PROMPT_TEMPLATE  The request template for each client.
#                       {client_profile} is replaced automatically
#                       with the actual profile text from clients.txt.
#
# Reminder: temperature is 0.4 — consistent and professional.
#           You have 50 free API calls per day.
#           3 clients x 2 versions = 6 API calls.
# ============================================================

SYSTEM_PROMPT = """
You are a professional software sales representative.

Strict rules:
- Use only facts explicitly provided in the client profile.
- Never invent client information.
- Never invent product features, capabilities, or benefits.
- Never make promises about results.
- Treat missing or unknown fields as unavailable.
- Do not guess or make assumptions.
- Adapt each email to the prospect's specific situation.
- If the contact name is unknown, use a neutral greeting.
- If client needs are unknown, ask about their needs.
- Follow all formatting requirements strictly.
"""

UNCERTAINTY_RULES = """
- Client information may be outdated.
- Do not present past client details as confirmed current facts.
- Naturally allow the recipient to confirm or correct the data.
- Use conditional language when referring to client circumstances.
- Acknowledge uncertainty without apologies or disclaimers.
- Keep the email personal, confident, and natural.
"""

UPDATED_SYSTEM_PROMPT = SYSTEM_PROMPT + UNCERTAINTY_RULES

USER_PROMPT_TEMPLATE = """
Client profile:

{client_profile}

Write a personalized outreach email.
- Use the contact name if available; otherwise use a neutral greeting.
- Reference at least two specific details if available.
- If information is missing, ask a relevant question without guessing.
- Adapt the message to the client's actual situation.
- Write exactly 5 non-empty lines separated by newline characters.
- Do not include a subject line, signature, or placeholders.
- Do not invent any information or product claims.
- End with a clear call to action.
- Return only the email.
"""

if __name__ == "__main__":
    load_env()
    clients = load_clients()
    original_emails = []
    updated_emails = []
    for client in clients:
        user_prompt = USER_PROMPT_TEMPLATE.format(client_profile=client)
        original_emails.append(call_ai(SYSTEM_PROMPT, user_prompt))
        updated_emails.append(call_ai(UPDATED_SYSTEM_PROMPT, user_prompt))
    generate_html(original_emails, updated_emails)
