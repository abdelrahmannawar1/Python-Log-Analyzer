
import pytest                                  # Test framework used to run and manage test cases

import subprocess                              # Used to run the Python script as a separate process
import sys                                     # Provides access to the current Python interpreter
from pathlib import Path                       # Used to work with file paths

from log_analyzer import analyze_logs, generate_report  # Import the functions we want to test


# Test 1: Check that the main program runs correctly when executed directly.
def test_main_execution(tmp_path):
    project_file = Path(__file__).parent / "log_analyzer.py"  # Get the path of the main Python file

    (tmp_path / "logs.txt").write_text(  # Create a temporary log file
        "[INFO] Started\n[ERROR] Something failed\n"  # Add sample log messages
    )

    subprocess.run(  # Execute the Python script in a separate process
        [sys.executable, str(project_file)],  # Use the current Python interpreter to run the script
        cwd=tmp_path,  # Set the temporary directory as the working directory
        check=True  # Raise an error if the script exits with a non-zero status
    )

    report = (tmp_path / "report.txt").read_text()  # Read the generated report file

    assert "INFO: 1" in report  # Verify that one INFO message was counted
    assert "ERROR: 1" in report  # Verify that one ERROR message was counted
    assert "WARN: 0" in report  # Verify that no WARN messages were counted


# Test 2: A level word inside the message must NOT be counted as that level.
def test_info_message_contains_error(tmp_path):
    log_file = tmp_path / "test_log.txt"  # Create a path for the temporary log file
    log_file.write_text("[INFO] No ERROR found\n")  # Write a message containing the word ERROR

    result = analyze_logs(log_file)  # Run the function that analyzes the log file

    assert result == {"WARN": 0, "ERROR": 0, "INFO": 1}  # Verify the complete dictionary and ignore ERROR inside the message


# Test 3: A missing file returns None (our contract).
def test_missing_file(tmp_path):
    result = analyze_logs(tmp_path / "missing.txt")  # Try to analyze a file that does not exist

    assert result is None  # Verify that the function returns None when the file is missing


# Test 4: Both "[WARN]" and "[WARNING]" must be counted as WARN.
def test_warning_is_counted_as_warn(tmp_path):
    log_file = tmp_path / "log.txt"  # Create a temporary log file

    log_file.write_text("[WARNING] Battery low\n[WARN] Hot\n")  # Write two warning messages using different formats

    assert analyze_logs(log_file)["WARN"] == 2  # Verify that both formats are counted as WARN


# Test 5: Leading spaces at the beginning of a line should be ignored.
def test_leading_whitespace_is_ignored(tmp_path):
    log_file = tmp_path / "log.txt"  # Create a temporary log file

    log_file.write_text("   [ERROR] Motor failure\n")  # Write an ERROR message with leading spaces

    assert analyze_logs(log_file)["ERROR"] == 1  # Verify that the ERROR message is counted correctly


# Test 6: An empty file should return all counters with zero values.
def test_empty_file(tmp_path):
    log_file = tmp_path / "log.txt"  # Create a temporary log file

    log_file.write_text("")  # Create an empty file without any log messages

    assert analyze_logs(log_file) == {"WARN": 0, "ERROR": 0, "INFO": 0}  # Verify that all counters remain zero


# Test 7: Verify that generate_report writes the correct log counts to a file.
def test_generate_report(tmp_path):
    results = {  # Define sample log analysis results
        "WARN": 2,  # Two warning messages
        "ERROR": 1,  # One error message
        "INFO": 3  # Three information messages
    }

    output_file = tmp_path / "report.txt"  # Define the path of the output report file

    generate_report(results, output_file)  # Generate the report using the sample results

    content = output_file.read_text()  # Read the generated report content

    assert "===== LOG REPORT =====" in content  # Verify that the report contains its title
    assert "WARN: 2" in content  # Verify that the warning count is correct
    assert "ERROR: 1" in content  # Verify that the error count is correct
    assert "INFO: 3" in content  # Verify that the information count is correct


# Test 8: Verify that generate_report handles an empty results dictionary.
def test_generate_report_empty_results(tmp_path):
    results = {}  # Create an empty dictionary with no log counts

    output_file = tmp_path / "empty_report.txt"  # Define the path of the output report file

    generate_report(results, output_file)  # Generate a report using the empty dictionary

    content = output_file.read_text()  # Read the generated report

    assert "===== LOG REPORT =====" in content  # Verify that the report title is written
    assert content.strip() == "===== LOG REPORT ====="  # Verify that no log counts are written
