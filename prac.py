from netmiko import ConnectHandler
from pathlib import Path
from datetime import datetime
import shutil
from dotenv import load_dotenv
import os
import yaml
import netmiko
from netmiko import NetmikoAuthenticationException
from netmiko import NetmikoTimeoutException



load_dotenv()

with open("inventory.yml", "r") as data:
   inventory =  yaml.safe_load(data)
Devices = inventory['Devices']



def connection(device):
    successful = []
    failed = []

    try:
        for device in Devices:

            with ConnectHandler(**device) as conn:
                print(f'connecting to {device["host"]} and pulling the running-config...')
                successful.append(device['host'])
                conn.enable()
                output = conn.send_command('show run',  read_timeout=120)
    except (NetmikoAuthenticationException, NetmikoTimeoutException) as e:
        print(f"your connection to {device['host']} has failed the reason is {e}")
        failed.append(device['host'])    
    for S_router, F_router in zip(successful, failed):
        print(f"the connection to {S_router} was successful and the connection to {F_router} has failed.")

    return output


output = ((connection(Devices)))

src = Path.cwd()
dest = Path(r"/home/apickens/backups/america1")


timestamp = datetime.now().strftime("%Y-%m-%d-%H-%M-%S")
file_name = f'config_backup_{timestamp}.txt'

def movefile(file_name, dest,):
    with open(f"{file_name}", "w") as f:
        f.write(output)
    print("*"*20)
    print("file has been moved successfully")
    print("*"*20 + "\n")
    shutil.move(str(file_name), str(dest))

movefile(file_name, dest)

