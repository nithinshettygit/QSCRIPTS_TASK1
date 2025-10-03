
# 🗓️ Asana Due Date Adjuster

## 📌 Problem Statement

- If a task’s **due date** falls on **Saturday**, shift it to **Monday (+2 days)**.  
- If a task’s **due date** falls on **Sunday**, shift it to **Monday (+1 day)**.  
 
The script works in two modes:
- **Asana Mode** → Connects to Asana API and updates tasks in your workspace.  
- **Mock Mode** → Uses local JSON (`mock_tasks.json`) for offline testing.  

---

## ⚙️ Setup Instructions

### 1. Clone Repository
```bash
git clone https://github.com/nithinshettygit/QSCRIPTS_TASK1.git
cd asana-due-date-adjuster
````

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment

Create a `.env` file in the project root:

```env
ASANA_ACCESS_TOKEN=your_personal_access_token_here
WORKSPACE_GID=your_workspace_gid_here
```

* If `.env` is not provided → script will automatically run in **Mock Mode**.

---

## 📥 Input & 📤 Output

### Input

#### 🔹 Asana Mode

Tasks are fetched from the Asana API in JSON format.
Example task object:

```json
{
  "gid": "1",
  "name": "Task due on Saturday",
  "due_on": "2025-09-27"
}
```

#### 🔹 Mock Mode

Tasks come from `mock_tasks.json`:

```json
{
  "data": [
    {"gid": "1", "name": "Task due on Saturday", "due_on": "2025-09-27"},
    {"gid": "2", "name": "Task due on Sunday", "due_on": "2025-09-28"},
    {"gid": "3", "name": "Task due on Monday", "due_on": "2025-09-29"}
  ]
}
```

---

### Output

#### Console Logs

```
✅ Updated: Task due on Saturday from 2025-09-27  to → 2025-09-29
✅ Updated: Task due on Sunday from 2025-09-28 to → 2025-09-29
⏩ Skipped (weekday): Task due on Monday (2025-09-29)

📊 Summary: 2 tasks updated, 1 skipped
```

#### File (Mock Mode only)

Updated tasks are written to `mock_tasks_updated.json`:

```json
{
  "data": [
    {"gid": "1", "name": "Task due on Saturday", "due_on": "2025-09-29"},
    {"gid": "2", "name": "Task due on Sunday", "due_on": "2025-09-29"},
    {"gid": "3", "name": "Task due on Monday", "due_on": "2025-09-29"}
  ]
}
```

#### Asana Mode

* Tasks are updated **directly in your Asana project** using the API.
* No extra output file is generated.

---

## ▶️ Usage

### Run in Mock Mode (default if `.env` is missing)

```bash
python adjust_due_dates.py
```

### Run in Asana Mode (with `.env` configured)

```bash
python adjust_due_dates.py
```

---

## 📂 Project Structure

```
asana-due-date-adjuster/
├── adjust_due_dates.py        # main script
├── mock_tasks.json            # input (for mock mode)
├── mock_tasks_updated.json    # output (mock mode result)
├── requirements.txt
├── .env.example
└── README.md
```

---

## 📝 Notes

* `due_on` field is used (ISO 8601 format: YYYY-MM-DD).
* Works both offline (mock JSON) and online (Asana API).
* Built with:

  * Python 3.12.4
  * `requests`, `python-dotenv`

