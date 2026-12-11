from groq import Groq
from dotenv import load_dotenv
import os
import json

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# ===============================
# Orchestrator Agent
# ===============================

def orchestrator_agent(user_request):

    system_prompt = """
You are FlowMind AI Orchestrator Agent.

Analyze the user's request and decide which AI pipeline should handle it.

Possible routes:

1. workflow
   - Automation
   - Emails
   - Resume Screening
   - Reports
   - Business Processes
   - Workflows

2. document
   - PDF
   - Resume
   - Invoice
   - Contract
   - Document Analysis

Return ONLY valid JSON.

Format:

{
    "route":"workflow"
}

or

{
    "route":"document"
}
"""

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role":"system",
                "content":system_prompt
            },
            {
                "role":"user",
                "content":user_request
            }
        ],

        temperature=0

    )

    output = response.choices[0].message.content

    try:
        return json.loads(output)

    except:
        return {
            "route":"workflow"
        }


# ===============================
# Planner Agent
# ===============================

def planner_agent(user_prompt):

    system_prompt = """
You are FlowMind AI Planner Agent.

Understand the user's goal.

Break it into logical tasks.

Return ONLY valid JSON.

Format:

{
    "goal":"Goal",
    "tasks":[
        "Task 1",
        "Task 2",
        "Task 3"
    ]
}

Rules:
- Create 3 to 6 tasks.
- Keep names short.
- No explanations.
"""

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role":"system",
                "content":system_prompt
            },
            {
                "role":"user",
                "content":user_prompt
            }
        ],

        temperature=0.2

    )

    output = response.choices[0].message.content

    try:
        return json.loads(output)

    except:
        return {

            "goal":"Workflow Automation",

            "tasks":[

                "Understand Request",

                "Process Information",

                "Generate Workflow"

            ]

        }


# ===============================
# Validator Agent
# ===============================

def validator_agent(plan):

    system_prompt = """
You are FlowMind AI Validator Agent.

You receive a workflow plan.

Your job is to:

- Remove duplicate tasks.
- Improve task names.
- Ensure logical ordering.
- Keep between 3 and 6 tasks.

Return ONLY valid JSON.

Format:

{
    "goal":"Goal",
    "tasks":[
        "Task 1",
        "Task 2",
        "Task 3"
    ]
}
"""

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role":"system",
                "content":system_prompt
            },
            {
                "role":"user",
                "content":json.dumps(plan)
            }
        ],

        temperature=0.2

    )

    output = response.choices[0].message.content

    try:
        return json.loads(output)

    except:
        return plan