import os

base = "/var/app/logs"

for root, dirs, files in os.walk("/var/app/log/"):
    for file in files:
        if file.endswith('.log'):
            full_path = os.path.join(root, file)

            with open(full_path, 'r') as f:
                count = 0
                for line in f:
                    if 'ERROR' in line:
                        count+= 1
                    if count > 5:
                        print(full_path)







