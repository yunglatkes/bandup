import sys
import os
import shutil
# pip required
from dotenv import load_dotenv
from zipfile import ZipFile
import getpass
import paramiko
from scp import SCPClient

## Take system argument and make artist folder

# Parse Artist and Album
filepath = sys.argv[1]

# From path to filname.zip
if '/' in filepath:
    filename = filepath.split('/')[-1]
else:
    filename = filepath

artist = filename.split(' - ')[0]
print("Arist: ", artist)

album  = filename.split(' - ')[1].split('.zip')[0]
print("Album: ", album)

# Make file in source directory (temporary)
os.makedirs(artist+ "/" + album)

with ZipFile(filepath) as z:
    z.extractall(artist + "/" + album)

## Get server from file or input.
# Get server address and user from .env
load_dotenv()
IP=(os.getenv('IP'))
USER=(os.getenv('SRV_USER'))
PATH=(os.getenv('REM_PATH'))

if IP == None or USER == None:
    IP = input("Write your server address: ")
    USER = input("Write your server username: ")
    with open(".env", "w", encoding="utf-8") as f:
        f.write(f"IP={IP}\n")
        f.write(f"SRV_USER={USER}\n")

if PATH == None:
    PATH = input("Write your music path: ")
    with open(".env", "a", encoding="utf-8") as f:
        f.write(f"IP={IP}\n")
        f.write(f"SRV_USER={USER}\n")

# Source - https://stackoverflow.com/a/3586168
# Posted by shahjapan, modified by community. See post 'Timeline' for change history
# Retrieved 2026-11-28, License - CC BY-SA 4.0
passwd = getpass.getpass(prompt='Password: ')
ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

# If it is blank, the user will input it on runtime.
ssh.connect(IP, username=USER, password=passwd)
# ssh_stdin, ssh_stdout, ssh_stderr = ssh.exec_command('touch ~/test')

scp = SCPClient(ssh.get_transport())
scp.put(artist, recursive=True, remote_path=PATH)

scp.close

# delete leftover Folder
shutil.rmtree(artist)
