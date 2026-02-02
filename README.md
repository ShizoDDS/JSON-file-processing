# JSON-file-processing

## 📌 Description

This project is a simple Python script for processing user actions stored in a JSON file.

The script:

* Removes duplicate records
* Counts total actions
* Finds the most popular action
* Counts actions per user
* Saves results to a TXT report and a cleaned JSON file

This project is suitable for junior-level backend or data processing tasks and demonstrates work with JSON, file I/O, and basic analytics.

---

## 📂 Project Structure

```
.
├── actions.json        # Input file with user actions
├── stats.json          # Output JSON with statistics
├── report.txt          # Output TXT report
├── main.py             # Main script
└── README.md           # Project documentation
```

---

## 🧾 Input Data Format (`actions.json`)

The input file must contain a list of objects with the following fields:

```json
[
  {
    "user_id": 1,
    "action": "login"
  },
  {
    "user_id": 2,
    "action": "logout"
  }
]
```

Duplicate records are automatically removed.

---

## ⚙️ What the Script Does

1. Reads data from `actions.json`
2. Removes duplicate records
3. Counts:

   * total number of actions
   * most popular action
   * number of actions per user
4. Saves results to:

   * `stats.json` (structured JSON output)
   * `report.txt` (human-readable report)

---

## 📄 Output Examples

### `report.txt`

```
Всего действий: 10
Самое популярное действие: login

Действия по пользователям:
1 - 3
2 - 5
3 - 2
```

### `stats.json`

```json
{
  "total_actions": 10,
  "most_popular_action": "login",
  "users": {
    "1": 3,
    "2": 5,
    "3": 2
  }
}
```

---

## ▶️ How to Run

1. Make sure Python 3.8+ is installed
2. Place `actions.json` in the project folder
3. Run the script:

```bash
python main.py
```

---

## 🛠 Technologies Used

* Python 3
* json
* collections.Counter

---

## 🎯 Purpose

This project demonstrates:

* Working with JSON files
* Data cleaning
* Basic analytics
* Backend-style data processing

It can be used as a portfolio project for freelance platforms like Fiverr or Kwork.

---

## 👤 Author

Junior Python Developer

---

## 📬 Contact

If you need a similar script or custom data processing solution, feel free to contact me.
