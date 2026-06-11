Markdown
# ⏰ Python CLI Alarm Clock

A lightweight, robust, and dependency-free terminal-based alarm clock. Built entirely with Python's standard library, this tool is highly portable and perfect for developers who prefer to stay in the command line.

## ✨ Features

- **No External Dependencies:** Runs on pure Python. No need for `pip install`.
- **Persistent Storage:** Alarms are saved locally to an `alarms.json` file.
- **Full CRUD Support:** Add, List, Edit, and Delete alarms effortlessly.
- **Toggle States:** Temporarily disable alarms without deleting them.
- **Low Resource Usage:** The background monitor uses efficient sleep intervals to keep CPU overhead near zero.
- **Audio Cue:** Utilizes the terminal's native ASCII bell (`\a`) for alerts.

## 🚀 Prerequisites

- **Python 3.6+** (Standard library only)

## 🛠️ Installation

1. Clone or download the repository containing `alarm.py`.
2. Open your terminal and navigate to the directory where `alarm.py` is located.
3. You're ready to go!

## 📖 Usage Guide

The application uses intuitive subcommands to manage your schedule.

### 1. Adding an Alarm
Use the `add` command followed by the time in 24-hour format (`HH:MM`). Optionally, add a custom label.
```bash
python alarm.py add 07:30 -l "Morning Workout"
python alarm.py add 15:45 -l "Deploy to staging"
2. Listing Alarms
View all configured alarms, their current status (ON/OFF), and their unique index numbers.

Bash
python alarm.py list
3. Editing an Alarm
Modify an existing alarm using its index number (found via the list command). You can change the time, the label, or toggle it on/off.

Bash
# Change the time
python alarm.py edit 0 --time 08:00

# Change the label
python alarm.py edit 1 --label "Team Standup"

# Turn an alarm ON or OFF
python alarm.py edit 0 --toggle

# Combine multiple edits
python alarm.py edit 0 --time 09:30 --label "Standup" --toggle
4. Deleting an Alarm
Remove an alarm permanently using its index number.

Bash
python alarm.py delete 0
5. Starting the Monitor
Start the background daemon that watches the time and triggers your alarms. Keep this terminal window open.

Bash
python alarm.py start
Note: Press Ctrl+C to cleanly exit the monitor.

🗄️ Data Storage
All alarms are saved in a local alarms.json file in the same directory as the script. You can safely back up or modify this file directly if needed.
