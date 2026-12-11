from tools import send_email, save_report, call_api


def execute_workflow(workflow, output):

    results = []

    for step in workflow:

        step_lower = step.lower()

        if "email" in step_lower:

            result = send_email(
                "demo@example.com",
                "FlowMind AI",
                output
            )

            results.append({
                "step": step,
                "result": result
            })

        elif "report" in step_lower:

            result = save_report(output)

            results.append({
                "step": step,
                "result": result
            })

        elif "api" in step_lower:

            result = call_api(
                "https://jsonplaceholder.typicode.com/posts/1"
            )

            results.append({
                "step": step,
                "result": result
            })

        else:

            results.append({

                "step": step,

                "result": {

                    "status": "completed",

                    "message": "Executed successfully."

                }

            })

    return results