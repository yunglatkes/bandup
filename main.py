import sys
import os
import getpass
import paramiko
from scp import SCPClient
from zipfile import ZipFile

# Parse Artist and Album
filepath = sys.argv[1]

# From path to filname.zip
if '/' in filepath:
    filename = filepath.split('/')[-1]
else:
    filename = filepath

print("Filename is:\n",filename)

artist = filename.split(' - ')[0]
print(artist)

album  = filename.split(' - ')[1].split('.zip')[0]
print(album)

os.makedirs(artist+ "/" + album)

with ZipFile(filepath) as z:
    z.extractall(artist + "/" + album)

# Source - https://stackoverflow.com/a/3586168
# Posted by shahjapan, modified by community. See post 'Timeline' for change history
# Retrieved 2026-11-28, License - CC BY-SA 4.0

# host = input("Enter hostname: ")
# user = input("Enter username: ")
passwd = getpass.getpass(prompt='Password: ')


ssh = paramiko.SSHClient()

ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

ssh.connect('192.168.8.138', username="raspberry", password=passwd)
# ssh_stdin, ssh_stdout, ssh_stderr = ssh.exec_command('touch ~/test')

scp = SCPClient(ssh.get_transport())
scp.put(artist, recursive=True, remote_path="/home/raspberry/music/artists/")

scp.close


# Filename has pattern
# Artist - Album.zip
# 
# Take Artist and Album and make folder in music-host:~/music/artist/artist/album

# cd ~/Downloads
# 
# scp 1
# 
# unzip filename
# 
# 
# 
# cd -
