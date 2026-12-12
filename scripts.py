import subprocess
import json

def get_authenticode_sign(file_path : str) -> str|None:
    command = f"Get-AuthenticodeSignature '{file_path}' | ConvertTo-Json"
    command_output = subprocess.run(["powershell", "-Command", command], text=True, capture_output=True)

    #print(command_output)
    output = json.loads(command_output.stdout)
    if 'Status' in output:
        if output['Status'] != 0:
            print(output['Status'], file_path)
            return str(output['Path'])