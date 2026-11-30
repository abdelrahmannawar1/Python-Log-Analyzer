# ---------- Part 1: count log levels from a file ----------
def analyze_logs(file_path):               # file_path = path of the log file to read

    result = {"WARN": 0, "ERROR": 0, "INFO": 0}   # counters, start at 0 for each level
    try:                                   # try to open the file; handle the error if missing
        with open(file_path, "r") as file: # "r" = read; `with` closes the file automatically

            for line in file:              # read the file one line at a time
                line = line.strip()        # remove spaces and "\n" from both ends of the line

                # check only the START of the line, so "[INFO] No ERROR found" is not counted as ERROR
                if line.startswith(("[WARN]", "[WARNING]")):   # both spellings count as WARN
                    result["WARN"] += 1

                elif line.startswith("[ERROR]"):   # elif: a line has one level only
                    result["ERROR"] += 1

                elif line.startswith("[INFO]"):
                    result["INFO"] += 1

        return result                      # return the dict after the whole file is read
    except FileNotFoundError:              # the file does not exist
        print(f"File Not Found Error :{file_path} ")
        return None                        # contract: missing file -> None (tests check `is None`)


# ---------- Part 2: write the counts to a report file ----------
def generate_report(results, output_file): # results = the dict returned by analyze_logs
    with open(output_file, "w") as file:   # "w" = write (creates the file or overwrites it)
        file.write("===== LOG REPORT =====\n")        # report title
        for log_type, count in results.items():       # loop over each (level, count) pair
            file.write(f"{log_type}: {count}\n")      # "\n" puts each level on its own line


# ---------- Part 3: run only when this file is executed directly ----------
if __name__ == "__main__":                 # False when another file imports this one (e.g. the tests)
    results = analyze_logs("logs.txt")
    if results is not None:                # skip the report if the log file was missing
        generate_report(results, "report.txt")