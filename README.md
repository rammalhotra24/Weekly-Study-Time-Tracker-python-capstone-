# Study Time Tracker

## Student Details

-   **Name:** Ram Malhotra
-   **Roll Number:** 2601410037
-   **Course:** B.Tech CSE (Cybersecurity)

## Project Overview

The **Study Time Tracker** is a menu-driven Python application that
helps a student record and analyse study time over one week.

Each study session contains three fields:

-   **Day:** A number from 1 to 7, where 1 represents Monday.
-   **Subject:** The name of the subject studied.
-   **Minutes:** A positive whole number representing the time spent
    studying.

Example record: `1,Python,45`

## Features

The application provides five menu options:

1.  **Add Study Session** -- Enter a day, subject, and number of
    minutes. The session is saved to a CSV file.
2.  **View Saved Sessions** -- Display all study sessions stored in the
    CSV file.
3.  **Show Summary** -- Calculate total study time, average minutes per
    session, and the longest session. It also displays total study
    minutes grouped by subject and by day.
4.  **Display Charts** -- Generate a bar chart of total study minutes by
    subject and a line chart of total study minutes by day.
5.  **Exit** -- Close the application.

## Technologies and Libraries

-   **Python** -- Main programming language.
-   **CSV module** -- Stores and reads study-session records.
-   **NumPy** -- Calculates total, average, and maximum study time.
-   **Pandas** -- Reads and groups study-session data for summaries.
-   **Matplotlib** -- Creates the bar chart and line chart.

## Project Structure

``` text
Study-Time-Tracker/
├── study_tracker.py
├── study_log.csv
└── README.md
```

The program creates `study_log.csv` with 10 sample sessions the first
time it runs, if the file does not already exist. New sessions are
appended to this file and remain saved for future runs.

## Sample Data

The initial CSV contains 10 sessions across three subjects (Python,
Math, and Physics) and seven different days.

    Day Subject     Minutes
  ----- --------- ---------
      1 Python           45
      1 Math             30
      2 Python           60
      2 Physics          40
      3 Math             50
      4 Physics          35
      5 Python           55
      5 Math             25
      6 Physics          45
      7 Python           30

## Installation

Make sure Python is installed. Install the required third-party
libraries using:

``` bash
pip install numpy pandas matplotlib
```

## How to Run

Open a terminal in the project folder and run:

``` bash
python study_tracker.py
```

Follow the on-screen menu and enter the number for the required
operation.

## Input Validation and Error Handling

The program checks that:

-   The day is a whole number from 1 to 7.
-   The subject is not empty.
-   Study minutes are a positive whole number.
-   Invalid numeric input is handled using `try-except`.
-   A missing CSV file is handled with a clear message when records are
    loaded.

## Charts

The application generates two charts:

-   **Bar chart:** Total study minutes for each subject.
-   **Line chart:** Total study minutes for each recorded day, in day
    order.

Both charts include a title and axis labels.

## Conclusion

The Study Time Tracker demonstrates the use of Python classes,
functions, loops, conditional statements, CSV file handling, NumPy,
Pandas, Matplotlib, and exception handling in a simple practical
application.
