Student Grade Management System

A web-based application built with Python and Streamlit that lets students record assessment scores, track upcoming deadlines, calculate module averages and estimate their degree classification.

Developed as part of Software Development - Assessment 2 at Canterbury Christ Church University.


## Table of Contents
1. [Features](#features)
2. [Technologies Used](#technologies-used)
3. [Installation process](#installation)
4. [Running the App] (#running-the-app)
5. [Usage](#usage)
6. [Grading Rules](#grading-rules)
7. [Project Structure](#project-structure)
8. [Design Overview](#design-overview)
9. [Testing](#testing)
10. [Known Issues and Future Improvements](#known-issues-and-future-improvements)
11. [Team](#team)

---

## Features
- Add, edit and delete modules and assessments
- Record scores and assessment weightings
- Due-date reminders for upcoming assessments
- Automatic module average calculation
- Degree classification estimate (First, 2:1, 2:2, Third)
- Data saved between sessions in [JSON / CSV / SQLite]

## Technologies Used
- Python [3.11]
- Streamlit (user interface)
- [pandas] (data handling and tables)
- [JSON / CSV / SQLite] (data storage)
- Git and GitHub (version control)

## Installation
1. Make sure Python [3.11 or newer] is installed.
2. Clone the repository:
   ```
   git clone [repository URL]
   cd [project-folder]
   ```
3. (Recommended) Create and activate a virtual environment:
   ```
 python -m venv venv
  venv\Scripts\activate        # Windows
   source venv/bin/activate     # macOS / Linux
   ```
4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Running the App
```
streamlit run app.py
```
Streamlit will open the app in your browser, usually at `http://localhost:8501`.

## Usage
1. **Add a module:** open the *Modules* page and enter the module name, code and credits.
2. **Add an assessment:** choose a module, then enter the title, percentage(%) and due date.
3. **Enter a score:** select the assessment and enter your mark (0–100).
4. **View results:** open the *Summary* page to see module averages, upcoming deadlines and your estimated classification.

## Grading Rules
| Average  | Classification     |
|----------|--------------------|
| 70+      | First              |
| 60–69    | Upper Second (2:1) |
| 50–59    | Lower Second (2:2) |
| 40–49    | Third              |
| Below 40 | Fail               |

- Module average = sum of (score × percentage) ÷ 100
- Overall classification is based on [describe: e.g. credit-weighted average of all modules]

## Project Structure
```
project/
├── app.py             # Streamlit entry point
├── pages/             # Extra Streamlit pages (Modules, Assessments, Summary)
├── models/            # Module and Assessment classes
├── services/          # Average, classification and reminder logic
├── storage/           # Saving and loading data
├── tests/             # Unit tests
├── docs/              # Architecture, use case and activity diagrams
├── requirements.txt
└── README.md
```

## Design Overview
The system uses a layered architecture: a Streamlit interface layer, a logic layer for calculations and reminders, and a storage layer for saving data:
- Architecture diagram
- Use case diagram
- Activity diagram

## Testing
Run the tests with:

Tests cover average calculations, classification boundaries and invalid input handling. Manual test results: [link or appendix reference].

## Known Issues and Future Improvements
- Reminders only appear while the app is open
- No support for resit marks
- Export results to PDF or CSV

## Team
| Name   | Role                     |

| [Name] |  Coding |
| [Name] |  Architectural Design/Diagrams|
| [Name] |  Testing and docs |

## Licence
Created for educational purposes as part of Canterbury Christ Church University coursework.
