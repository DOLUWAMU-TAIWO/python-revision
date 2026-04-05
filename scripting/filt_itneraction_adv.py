import os
import subprocess


with open("/Users/modocentral/PycharmProjects/Revision/scripting/logs.txt" , 'r') as f:
    for line in f:
        log = (line.strip())
        if "ERROR" in log:
            print(log)



