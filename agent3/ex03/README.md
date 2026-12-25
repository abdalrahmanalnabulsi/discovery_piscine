# Exercise 00

## Data vs Invention

### Test A — No data

**Subject: Simplify Your Healthcare Operations**

Hi,

Managing healthcare operations can be challenging, especially when balancing administrative tasks and patient care.

Our software solutions are designed to help healthcare organizations streamline workflows, improve efficiency, and reduce administrative workloads.

Would you be available for a brief conversation to explore how we could support your organization?

Best regards,  
Sales Representative

### Test B — With real data

**Subject: Centralizing Patient Data Before Your Q3 Audit**

Hi Sophie Nguyen,

With MediCare Solutions currently relying on Excel and paper-based patient records, centralizing patient data could help reduce your team's manual workload.

Given your upcoming Q3 audit, I'd welcome the opportunity to discuss a software solution that addresses these challenges.

Would you be available for a brief conversation?

Best regards,  
Sales Representative

## Reading the Room

### Without System Prompt

Hi Sophie Nguyen,  
I understand MediCare Solutions relies on Excel and paper-based patient records.  
Centralizing patient data could help reduce your team's manual workload.  
I'd like to discuss a potential solution before your Q3 audit.  
Would you be available for a brief conversation?

### With System Prompt (simulated)

Hi Sophie Nguyen,  
MediCare Solutions currently uses Excel and paper-based patient records.  
Your team faces a heavy manual workload without a centralized patient data system.  
I'd welcome a conversation about your needs before the Q3 audit.  
Would you be open to a brief discussion?

## First Email

### SYSTEM_PROMPT

```python
SYSTEM_PROMPT = """
You are a professional sales representative
at a software company.

- Write short, personalized outreach emails.
- Never invent client information.
- Use only explicitly provided client data.
- Handle missing information without guessing.
- Never make unsupported product claims.
- Maintain a natural and professional tone.
"""
```

### USER_PROMPT_TEMPLATE

```python
USER_PROMPT_TEMPLATE = """
Here is the client profile:

{client_profile}

Write a personalized outreach email.

Requirements:
- Address the contact by their correct name.
- Reference at least 2 specific profile details.
- Write 5 to 8 non-empty lines.
- End with a clear call to action.
- Do not invent any information.
- Return only the email without extra commentary.
"""
```

## Three Clients No Excuses

### Hardest Client

The third client is the hardest to write for because all substantive profile fields are unknown. The email must focus on discovering current needs rather than inventing details.

### System Prompt Addition

```text
- Client information may be outdated.
- Do not present past client details as confirmed current facts.
- Naturally allow the recipient to confirm or correct the data.
- Use conditional language when referring to client circumstances.
- Acknowledge uncertainty without apologies or disclaimers.
- Keep the email personal, confident, and natural.
```

### Run

Run `python3 outreach.py` with the Groq key in `.env` to generate six emails. Review both versions before submission.
