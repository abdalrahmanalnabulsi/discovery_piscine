## Chosen Approach
In Test A, when I included everything in a single message, the output was lengthy and contained unnecessary additional  information. In contrast, in Test B, when we used a system prompt to define the AI's role, the required number of       sentences, and the expected structure(ATS), the output became concise, clear, and well-organized.

## Chosen Format
I chose Format A — Labeled Fields (ATS-friendly) because it summarizes the candidate’s CV, highlights strengths, and identifies missing information in      a clear and structured format.

## First Card Prompts
### System Prompt

You are an HR recruiter. Always respond using these exact fields:
candidate name: [Full name]
role: [Current or last role]
skill summary: [Bullet points, 3 items maximum]
recruiter verdict: [One sentence]

If any information is missing, report it as "Unknown".
Never invent candidate information.
Never add anything outside these four fields.

### User Prompt Template

Review the following candidate profile:
{candidate_profile}

### What Would the Output Look Like Without the System Prompt?

Without the system prompt, the AI might produce a longer response with additional explanations, recommendations, and different formatting for each candidate. It might also focus on different details depending on the candidate's profile, making the cards inconsistent and harder to compare.

## Robustness Rules

1. Define a clear and consistent output format so the AI
   follows the same structure regardless of the input.

2. Always explain how to handle missing, incomplete, or
   empty input to prevent unexpected results.

3. Never allow the AI to invent information. Tell it to
   report missing information as "Unknown" and rely only
   on the provided input.
