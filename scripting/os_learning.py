import os
from dotenv import load_dotenv

# Check if something exists
if os.path.exists('/var/log/app.log'):
    print("File exists")

# Get file size
size = os.path.getsize('/var/log/app.log')
print(f"File is {size} bytes")

# List files in a directory
files = os.listdir('/var/log')
for f in files:
    print(f)

# Find all .log files recursively
for root, dirs, files in os.walk('/var/log'):
    for file in files:
        if file.endswith('.log'):
            full_path = os.path.join(root, file)
            print(full_path)

# Read an env var (useful for credentials, config paths)
load_dotenv('/.env')

for key, value in os.environ.items():
    print(f"{key}={value}")

for root, dirs, files in os.walk('/var/log'):
   for directory in dirs:
       full_path= os.path.join(root, directory)
       print(full_path)
load_dotenv('/.env')

home = os.environ.get('HOME')
print(home)


