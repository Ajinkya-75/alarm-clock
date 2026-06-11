import argparse
import json
import time
import datetime
import os
import sys

ALARM_FILE = "alarms.json"

def load_alarms():
    """Loads alarms from the local JSON file. Returns an empty list if none exist."""
    if not os.path.exists(ALARM_FILE):
        return []
    try:
        with open(ALARM_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_alarms(alarms):
    """Saves the current state of alarms to the JSON file."""
    with open(ALARM_FILE, "w") as f:
        json.dump(alarms, f, indent=4)

def add_alarm(time_str, label):
    """Validates and adds a new alarm."""
    try:
        datetime.datetime.strptime(time_str, "%H:%M")
    except ValueError:
        print("Error: Time must be in valid HH:MM format (24-hour).")
        sys.exit(1)

    alarms = load_alarms()
    alarms.append({"time": time_str, "label": label, "active": True})
    save_alarms(alarms)
    print(f"✅ Alarm added for {time_str} with label: '{label}'.")

def list_alarms():
    """Prints all configured alarms and their statuses."""
    alarms = load_alarms()
    if not alarms:
        print("No alarms currently set.")
        return
    
    print("\n--- Active & Past Alarms ---")
    for idx, a in enumerate(alarms):
        status = "🟢 ON " if a["active"] else "🔴 OFF"
        print(f"[{idx}] {status} | {a['time']} | {a['label']}")
    print("----------------------------\n")

def delete_alarm(index):
    """Deletes an alarm by its list index."""
    alarms = load_alarms()
    if not (0 <= index < len(alarms)):
        print(f"Error: No alarm found at index {index}. Run 'list' to see valid indices.")
        sys.exit(1)
        
    removed = alarms.pop(index)
    save_alarms(alarms)
    print(f"🗑️ Deleted alarm [{index}]: {removed['time']} - {removed['label']}")

def edit_alarm(index, time_str=None, label=None, toggle=False):
    """Edits an existing alarm's time, label, or active status."""
    alarms = load_alarms()
    if not (0 <= index < len(alarms)):
        print(f"Error: No alarm found at index {index}.")
        sys.exit(1)

    alarm = alarms[index]

    if time_str:
        try:
            datetime.datetime.strptime(time_str, "%H:%M")
            alarm["time"] = time_str
        except ValueError:
            print("Error: Time must be in valid HH:MM format (24-hour).")
            sys.exit(1)
    
    if label:
        alarm["label"] = label
        
    if toggle:
        alarm["active"] = not alarm["active"]

    save_alarms(alarms)
    status = "🟢 ON" if alarm["active"] else "🔴 OFF"
    print(f"✏️ Updated alarm [{index}]: {status} | {alarm['time']} | {alarm['label']}")

def start_monitor():
    """Runs the background loop to check time and trigger alerts."""
    print("🚀 Starting alarm monitor. Press Ctrl+C to exit...")
    try:
        while True:
            now = datetime.datetime.now().strftime("%H:%M")
            alarms = load_alarms()
            triggered = False

            for a in alarms:
                if a["active"] and a["time"] == now:
                    print(f"\n\a⏰ ALARM! It's {now} - {a['label']} ⏰\a\n")
                    a["active"] = False  
                    triggered = True

            if triggered:
                save_alarms(alarms)
                time.sleep(60)
            else:
                time.sleep(10) 
    except KeyboardInterrupt:
        print("\nMonitor stopped by user. Exiting cleanly.")
        sys.exit(0)

def main():
    parser = argparse.ArgumentParser(description="A lightweight Python CLI Alarm Clock")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Command: Add
    parser_add = subparsers.add_parser("add", help="Add a new alarm")
    parser_add.add_argument("time", help="Time in HH:MM format (e.g., 07:30 or 14:00)")
    parser_add.add_argument("--label", "-l", default="Wake up!", help="Custom text label for the alarm")

    # Command: List
    subparsers.add_parser("list", help="List all configured alarms")

    # Command: Delete
    parser_del = subparsers.add_parser("delete", help="Delete an alarm")
    parser_del.add_argument("index", type=int, help="The index of the alarm to delete")

    # Command: Edit
    parser_edit = subparsers.add_parser("edit", help="Edit an existing alarm")
    parser_edit.add_argument("index", type=int, help="The index of the alarm to edit")
    parser_edit.add_argument("--time", "-t", help="New time in HH:MM format")
    parser_edit.add_argument("--label", "-l", help="New custom text label")
    parser_edit.add_argument("--toggle", action="store_true", help="Toggle the alarm ON/OFF")

    # Command: Start
    subparsers.add_parser("start", help="Start the daemon to monitor and trigger alarms")

    args = parser.parse_args()

    # Routing based on user input
    if args.command == "add":
        add_alarm(args.time, args.label)
    elif args.command == "list":
        list_alarms()
    elif args.command == "delete":
        delete_alarm(args.index)
    elif args.command == "edit":
        if not (args.time or args.label or args.toggle):
            print("Error: You must provide at least one field to edit (--time, --label, or --toggle).")
            sys.exit(1)
        edit_alarm(args.index, args.time, args.label, args.toggle)
    elif args.command == "start":
        start_monitor()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()