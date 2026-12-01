import sys
import os
import shutil
# pip required
from dotenv import load_dotenv
from zipfile import ZipFile
import getpass
import paramiko
from scp import SCPClient

# Parse Artist and Album
filepath = sys.argv[1]

# From path to filname.zip
if '/' in filepath:
    filename = filepath.split('/')[-1]
else:
    filename = filepath

print("Filename is: ",filename)

artist = filename.split(' - ')[0]
print("Arist: ", artist)

album  = filename.split(' - ')[1].split('.zip')[0]
print("Album: ", album)

# Make file in source directory (temporary)
os.makedirs(artist+ "/" + album)

with ZipFile(filepath) as z:
    z.extractall(artist + "/" + album)

# Get server address and user from .env
load_dotenv()
IP=(os.getenv('IP'))
USER=(os.getenv('SRV_USER'))

if IP == None or USER == None:
    IP = input("Write your server address: ")
    USER = input("Write your server username: ")
    with open(".env", "w", encoding="utf-8") as f:
        f.write(f"IP={IP}\n")
        f.write(f"SRV_USER={USER}\n")
#
# Source - https://stackoverflow.com/a/3586168
# Posted by shahjapan, modified by community. See post 'Timeline' for change history
# Retrieved 2026-11-28, License - CC BY-SA 4.0
passwd = getpass.getpass(prompt='Password: ')
ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

# TODO Make this an environmental variable
# If it is blank, the user will input it on runtime.
ssh.connect(IP, username=USER, password=passwd)
# ssh_stdin, ssh_stdout, ssh_stderr = ssh.exec_command('touch ~/test')

scp = SCPClient(ssh.get_transport())
# TODO make this definable
scp.put(artist, recursive=True, remote_path=REM_PATH)

scp.close

# delete leftover Folder
shutil.rmtree(artist)
