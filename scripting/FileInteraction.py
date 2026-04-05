# Simple way
with open('/var/log/app.log', 'r') as f:
    content = f.read()  # entire file as one string

# Line by line (better for large files)
with open('/var/log/app.log', 'r') as f:
    for line in f:
        print(line.strip())  # strip() removes newline

with open('/tmp/output.txt', 'w') as f:
    f.write("Hello\n")
    f.write("World\n")

# Append to existing file
with open('/tmp/output.txt', 'a') as f:
    f.write("New line\n")