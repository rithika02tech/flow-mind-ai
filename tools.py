import requests
import datetime


def send_email(recipient, subject, body):
    return {
        "status": "success",
        "message": f"Email would be sent to {recipient}"
    }


def save_report(content):

    filename = f"report_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write(content)

    return {
        "status": "success",
        "message": f"Report saved as {filename}"
    }


def call_api(url):

    try:

        response = requests.get(url, timeout=10)

        return {
            "status": response.status_code,
            "message": response.text[:200]
        }

    except Exception as e:

        return {
            "status": "failed",
            "message": str(e)
        }