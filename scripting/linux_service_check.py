import subprocess

# List of Linux services you want to check
services = ["nginx", "docker"]


def check_service(service) -> bool:
    """
    Check whether a Linux systemd service is active.

    Returns:
        True  if the service is active
        False otherwise
    """

    # subprocess.run() executes an external command.
    # It returns a CompletedProcess object.
    #
    # ["systemctl", "is-active", service]   → command + args as a list
    # capture_output=True                  → store stdout/stderr so Python can read them
    # text=True                            → decode output as a normal string instead of bytes
    #
    # Official docs:
    # https://docs.python.org/3/library/subprocess.html#subprocess.run
    r = subprocess.run(
        ["systemctl", "is-active", service],
        capture_output=True,
        text=True
    )

    # r.stdout contains the actual command output, e.g. "active\n"
    # strip() removes newline characters ("\n")
    status = r.stdout.strip()

    # Compare the status text directly
    if status == "active":
        print(service, "is working correctly")
        return True
    else:
        print(service, "is NOT active:", status)
        return False


# Loop through services and check each one
for service in services:
    result = check_service(service)

    r = subprocess.run(
        ["grep", "ERROR"],
        input=log, ###fix pass in a log
        capture_output=True,
        text=True
    )

    result = r.stdout
    print(result)