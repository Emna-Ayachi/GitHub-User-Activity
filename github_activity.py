import sys
import json
import urllib.request
import urllib.error

def fetch_github_activity(username):
    url = f"https://api.github.com/users/{username}/events"
    try:
        with urllib.request.urlopen(url) as response:
            data = response.read().decode("utf-8")
            return json.loads(data)
    except urllib.error.HTTPError as e:
        print(f"HTTP Error: {e.code} - {e.reason}")
    except urllib.error.URLError as e:
        print(f"URL Error: {e.reason}")
    return None


def display_activity(events):
    if not events:
        print("No activity found.")
        return

    for event in events:
        event_type = event["type"]
        repo_name = event["repo"]["name"]

        if event_type == "PushEvent":
            commit_count = len(event["payload"]["commits"])
            print(f"- Pushed {commit_count} commits to {repo_name}")

        elif event_type == "IssuesEvent":
            action = event["payload"]["action"]
            print(f"- {action.capitalize()} a new issue in {repo_name}")

        elif event_type == "WatchEvent":
            print(f"- Starred {repo_name}")

        else:
            print(f"- {event_type} in {repo_name}")


def main():
    if len(sys.argv) < 2:
        print("Usage: github-activity <username>")
        sys.exit(1)
    username = sys.argv[1]
    events = fetch_github_activity(username)
    display_activity(events)


if __name__ == "__main__":
    main()
