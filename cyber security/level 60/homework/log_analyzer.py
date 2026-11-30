file_path = input("Enter log file path: ")

errors = []
warnings = []
failed = []
total = 0
file = open(file_path, 'r')

for line in file:
    total += 1
    if "ERROR" in line: errors.append(line)
    if "WARNING" in line: warnings.append(line)
    if "FAILED" in line: failed.append(line)
file.close()

print("Security Report")
print("Total entries:", total)
print("Errors:", len(errors))
print("Warnings:", len(warnings))
print("Failed:", len(failed))