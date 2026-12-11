from groq import Groq
import os
import json
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


# ============================
# Workflow Agent
# ============================

def workflow_agent(plan):

    system_prompt = """
You are FlowMind AI Workflow Agent.

You receive a goal and a list of tasks from another AI Planner Agent.

Your job is to convert them into an intelligent automation workflow.

Return ONLY valid JSON.

Format:

{
    "workflow":[
        "Step 1",
        "Step 2",
        "Step 3"
    ],
    "output":"Short explanation of the workflow."
}

Rules:
- Create 3 to 6 workflow steps.
- Keep step names short.
- Think like Zapier, Make.com or n8n.
- Do not write markdown.
- Do not explain anything outside JSON.
"""

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[

            {
                "role": "system",
                "content": system_prompt
            },

            {
                "role": "user",
                "content": json.dumps(plan)
            }

        ],

        temperature=0.2

    )

    output = response.choices[0].message.content

    try:

        data = json.loads(output)

        workflow = data["workflow"]

        explanation = data["output"]

    except:

        workflow = [

            "Trigger",

            "AI Processing",

            "Generate Output"

        ]

        explanation = output

    return workflow, explanation


# ============================
# Document Agent
# ============================

def analyze_document(text):

    system_prompt = """

You are FlowMind AI Document Agent.

Analyze the given document.

Return ONLY valid JSON.

Format:

{
    "title":"Document Name",
    "summary":"Short Summary",
    "key_points":[
        "Point 1",
        "Point 2",
        "Point 3"
    ],
    "workflow":[
        "Step 1",
        "Step 2",
        "Step 3"
    ]
}

Rules:
- Understand the document.
- Extract important information.
- Create a workflow based on the document.
- Do not write markdown.
- Do not write explanations.

"""

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[

            {
                "role": "system",
                "content": system_prompt
            },

            {
                "role": "user",
                "content": text[:6000]
            }

        ],

        temperature=0.3

    )

    output = response.choices[0].message.content

    try:

        return json.loads(output)

    except:

        return {

            "title": "Document Analysis",

            "summary": output,

            "key_points": [],

            "workflow": [

                "Extract Document",

                "Analyze Content",

                "Generate Report"

            ]

        }