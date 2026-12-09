import sys
import os
import shutil
from zipfile import ZipFile
import getpass

from dotenv import load_dotenv
import paramiko
from scp import SCPClient

## Take system argument and make artist folder
## Define album and artist
## e.g. 'uv run ~/Downloads/Artist - Album.zip'
##        local device  --->  remote server
##      /home/<server>/music/<Artist>/<Album>
def arg_to_path():
    filepath = sys.argv[1]
    # From path to filname.zip
    if '/' in filepath:
        # ~/Downloads/Artist - Album.zip 
        # -> Artist - Album.zip
        filename = filepath.split('/')[-1]
    else:
        filename = filepath

    # Define artist and album
    artist = filename.split(' - ')[0]
    print("Arist: ", artist)
    album  = filename.split(' - ')[1].split('.zip')[0]
    print("Album: ", album)

    # Make tmp directory in source directory
    os.makedirs(artist+ "/" + album)

    # Extract the zip file into the above dir
    with ZipFile(filepath) as z:
        z.extractall(artist + "/" + album)
    return artist, album

## Get server from file or input.
# Get server address and user from .env
def scp_dir(artist, album):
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

    passwd = getpass.getpass(prompt='Password: ')
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    # If it is blank, the user will input it on runtime.
    ssh.connect(IP, username=USER, password=passwd)
    # ssh_stdin, ssh_stdout, ssh_stderr = ssh.exec_command('touch ~/test')

    scp = SCPClient(ssh.get_transport())
    scp.put(artist, recursive=True, remote_path=PATH)

    scp.close()

    # delete leftover directory
    shutil.rmtree(artist)

def main():
    album, artist = arg_to_path()
    scp_dir(artist, album)

if __name__ == "__main__":
    main()
