import os
import sys
import requests

WEBEX_TOKEN = os.getenv("WEBEX_TOKEN")
WEBEX_ROOM_ID = os.getenv("WEBEX_ROOM_ID")
AUTHOR = os.getenv("COMMIT_AUTHOR", "Unknown")
BRANCH = os.getenv("GIT_BRANCH", "main")
COMMIT_MSG = os.getenv("COMMIT_MSG", "No commit message")
STATUS = sys.argv[1] if len(sys.argv) > 1 else "SUCCESS"


def send_webex_message():
    if not WEBEX_TOKEN or not WEBEX_ROOM_ID:
        print("Error: WEBEX_TOKEN and WEBEX_ROOM_ID must be set.")
        sys.exit(1)

    icon = "✅" if STATUS == "SUCCESS" else "❌"
    markdown = (
        f"{icon} **DEVASC Social Coding Deployment — {STATUS}**\n"
        f"- **Author:** {AUTHOR}\n"
        f"- **Branch:** `{BRANCH}`\n"
        f"- **Commit:** {COMMIT_MSG}"
    )

    headers = {
        "Authorization": f"Bearer {WEBEX_TOKEN}",
        "Content-Type": "application/json",
    }
    payload = {
        "roomId": WEBEX_ROOM_ID,
        "markdown": markdown,
    }

    response = requests.post(
        "https://webexapis.com/v1/messages",
        headers=headers,
        json=payload,
        timeout=15,
    )
    response.raise_for_status()
    print(f"Webex notification sent ({STATUS}).")


if __name__ == "__main__":
    send_webex_message()