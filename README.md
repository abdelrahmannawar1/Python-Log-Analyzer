# Python Log Analyzer

 Project Overview

Python Log Analyzer is a Python-based project designed to read log files, analyze their content, and count different log levels such as INFO, WARNING, and ERROR.

The project helps identify and summarize important events in log files, making log analysis easier and more organized.
 
  Features

- Read and process log files line by line.
- Count different log levels:
  - INFO
  - WARNING / WARN
  - ERROR
- Handle missing files using exception handling.
- Generate a summary of log levels.
- Automated unit testing using Pytest.
- Validate log analysis functionality through test cases.

 Technologies Used

- Python 3
- Pytest
- Git & GitHub

 Project Structure

```text
Python-Log-Analyzer/
│
├── log_analyzer.py
├── test_log_analyzer.py
├── logs.txt
├── report.txt
├── README.md
└── .gitignore
```

 How to Run

 1. Clone the repository

```bash
git clone https://github.com/abdelrahmannawar1/Python-Log-Analyzer.git
```

 2. Navigate to the project directory

```bash
cd Python-Log-Analyzer
```

 3. Install dependencies

```bash
pip install pytest
```

 4. Run the project tests

```bash
pytest -v
```

 Testing

The project uses Pytest to verify the functionality of the log analyzer.

Test scenarios include:

- Counting INFO log entries.
- Counting ERROR log entries.
- Counting WARN and WARNING entries.
- Handling empty log files.
- Handling missing files.
- Ensuring log levels are identified correctly at the beginning of each line.

 Project Goals

This project was developed to practice Python programming, file handling, exception handling, and automated software testing using Pytest.

It also demonstrates fundamental software quality assurance concepts through practical test cases.

 Author

**Abdelrahman Nawar**

Mechatronics Engineer | Software Testing & Automation

[GitHub Profile](https://github.com/abdelrahmannawar1)

