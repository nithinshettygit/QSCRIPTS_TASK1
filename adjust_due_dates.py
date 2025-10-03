import json
import os
import requests
from datetime import datetime, timedelta
from dotenv import load_dotenv

# Load env variables
load_dotenv()

ASANA_ACCESS_TOKEN = os.getenv("ASANA_ACCESS_TOKEN")
WORKSPACE_GID = os.getenv("WORKSPACE_GID")
ASANA_BASE_URL = "https://app.asana.com/api/1.0/tasks"


def is_weekend(date_str):
    date = datetime.strptime(date_str, "%Y-%m-%d")
    return date.weekday() in [5, 6]  # Saturday=5, Sunday=6


def shift_to_monday(date_str):
    date = datetime.strptime(date_str, "%Y-%m-%d")
    if date.weekday() == 5:  # Saturday
        return (date + timedelta(days=2)).strftime("%Y-%m-%d")
    elif date.weekday() == 6:  # Sunday
        return (date + timedelta(days=1)).strftime("%Y-%m-%d")
    return date_str


def process_task(task):
    """Process single task, adjust due date if weekend."""
    if not task.get("due_on"):
        return task, False

    old_due = task["due_on"]
    if is_weekend(old_due):
        new_due = shift_to_monday(old_due)
        task["due_on"] = new_due
        print(f"✅ Updated: {task['name']} from {old_due}  to → {new_due}")
        return task, True
    else:
        print(f"⏩ Skipped (weekday): {task['name']} ({old_due})")
        return task, False


def run_mock_mode():
    with open("mock_tasks.json") as f:
        data = json.load(f)

    updated, count = [], 0
    for task in data["data"]:
        new_task, changed = process_task(task)
        updated.append(new_task)
        if changed:
            count += 1

    with open("mock_tasks_updated.json", "w") as f:
        json.dump({"data": updated}, f, indent=2)

    print(f"\n💾 Updated tasks saved in mock_tasks_updated.json")
    print(f"📊 Summary: {count} tasks updated, {len(updated)-count} skipped")


def run_asana_mode():
    headers = {"Authorization": f"Bearer {ASANA_ACCESS_TOKEN}"}
    url = f"{ASANA_BASE_URL}?workspace={WORKSPACE_GID}&assignee=me&limit=20&opt_fields=name,due_on"
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print(f"❌ Error fetching tasks: {response.text}")
        return

    tasks = response.json().get("data", [])
    updated_count, skipped_count = 0, 0

    for task in tasks:
        if task.get("due_on") and is_weekend(task["due_on"]):
            new_due = shift_to_monday(task["due_on"])
            update_url = f"{ASANA_BASE_URL}/{task['gid']}"
            update_payload = {"data": {"due_on": new_due}}
            put_resp = requests.put(update_url, headers=headers, json=update_payload)

            if put_resp.status_code == 200:
                print(f"✅ Updated in Asana: {task['name']} → {new_due}")
                updated_count += 1
            else:
                print(f"⚠️ Failed to update {task['name']}: {put_resp.text}")
        else:
            print(f"⏩ Skipped (weekday): {task['name']}")
            skipped_count += 1

    print(f"\n📊 Summary: {updated_count} tasks updated, {skipped_count} skipped")


def main():
    if not ASANA_ACCESS_TOKEN or not WORKSPACE_GID:
        print("⚠️ Running in MOCK mode (no Asana access detected)...\n")
        run_mock_mode()
    else:
        print("🚀 Running in ASANA mode...\n")
        run_asana_mode()


if __name__ == "__main__":
    main()
