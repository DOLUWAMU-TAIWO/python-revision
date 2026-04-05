import subprocess

services= ["prometheus", "bird", "homed", "nginx"]
cmd = ["launchctl", "list"]

def check_services(service)-> bool:
    result = subprocess.run(cmd,
                   capture_output=True,
                   text=True
                   )
    output = result.stdout
    if service in output :
        return True
    else:
        return False

def service_check(services):
    for name in services:
        service_is_active = check_services(name)
        if service_is_active:
            print(name," is currently active")
        else:
            print(name, "is in-active!")

service_check(services)

subprocess.run()
