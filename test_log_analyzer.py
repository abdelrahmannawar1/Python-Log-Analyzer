import pytest                               # test framework (run with: pytest -v)
from log_analyzer import analyze_logs       # the function we are testing


# Test 1: a level word inside the message must NOT be counted as that level.
def test_info_message_contains_error(tmp_path):    # tmp_path = temp folder pytest creates and deletes
    log_file = tmp_path / "test_log.txt"           # path to a temp log file
    log_file.write_text("[INFO] No ERROR found\n") # create the file with one INFO line
    result = analyze_logs(log_file)                # run the function under test
    assert result == {"WARN": 0, "ERROR": 0, "INFO": 1}   # compare the WHOLE dict, "ERROR" in the message is ignored


# Test 2: a missing file returns None (our contract).
def test_missing_file(tmp_path):
    result = analyze_logs(tmp_path / "missing.txt")  # this file was never created
    assert result is None                            # `is None` is the right way to check for None


# Test 3: both "[WARN]" and "[WARNING]" count as WARN.    
def test_warning_is_counted_as_warn(tmp_path):
    log_file = tmp_path / "log.txt"
    log_file.write_text("[WARNING] Battery low\n[WARN] Hot\n")   # two lines, two spellings
    assert analyze_logs(log_file)["WARN"] == 2       # both must be counted


# Test 4: spaces at the start of a line are ignored.        
def test_leading_whitespace_is_ignored(tmp_path):
    log_file = tmp_path / "log.txt"
    log_file.write_text("   [ERROR] Motor failure\n")       # 3 spaces before the level
    assert analyze_logs(log_file)["ERROR"] == 1


# Test 5: an empty file gives all counters at zero.
def test_empty_file(tmp_path):
    log_file = tmp_path / "log.txt"
    log_file.write_text("")                                 # file with no lines
    assert analyze_logs(log_file) == {"WARN": 0, "ERROR": 0, "INFO": 0}