import subprocess
import os

# Define the PowerShell commands
commands = """

# Write the commands to a new PowerShell script file
with open('start_apis.ps1', 'w') as f:
    f.write(commands)

# Execute the PowerShell script
subprocess.run(["powershell.exe", "-ExecutionPolicy", "Bypass", "-File", os.path.join(os.getcwd(), 'start_apis.ps1')])