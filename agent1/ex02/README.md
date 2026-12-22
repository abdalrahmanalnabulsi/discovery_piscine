## Format Tests

# Format A — Labeled fields (ATS-friendly):
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
# Result:
PROFILE: Sophie Bernard is a customer support professional with 3 years of experience as a Customer Support Manager and a Bachelor's degree in Business Administration.

STRENGTHS: Demonstrates relevant experience in customer support management, conflict resolution, CRM tools, and fluent English communication.

WATCH OUT: No information provided about team size managed, leadership achievements, performance metrics, or specific CRM platforms used.

# Format B — Bullet list:
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.
# Result:
- Candidate Name: Sophie Bernard
- Professional Experience: 3 years as a Customer Support Manager.
- Key Skills: Conflict resolution, CRM tools, and fluent English.
- Education: Bachelor’s Degree in Business Administration.
- Professional Profile: Customer Support Manager with 3 years of experience handling customer relations, resolving conflicts, and using CRM systems.
- Recruiter Assessment: Promising candidate for Customer Support Manager or Customer Experience Supervisor positions.
- Recommendation: Shortlist for an interview to assess leadership, team management, and customer satisfaction           achievements.

# Format C — One-line verdict:
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.
# Result:
SHORTLIST: Strong customer support management experience, conflict resolution skills, CRM proficiency, fluent English, and a relevant bachelor's degree; verify leadership scope and measurable achievements during interview.


### I chose Format A because it summarizes the candidate’s CV, highlights strengths, and identifies missing information in a clear and structured format.

## USER_PROMPT_TEMPLATE vs. USER_PROMPT

The USER_PROMPT_TEMPLATE uses a placeholder `{candidate_profile}` that is automatically replaced with each candidate's information, while the USER_PROMPT in the previous article.py project contained a fixed request about a specific article.
This matters because the template allows the program to process multiple candidates automatically using the same instructions, without manually rewriting the prompt for each candidate.
