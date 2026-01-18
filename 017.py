from myprint import print
import os
import shutil
import time

with open("source.txt", "w") as f:
    f.write("this is some dummy content.")

time.sleep(1)
try:
    shutil.copy("source.txt", "destination.txt")
    print("copy successful: 'destination.txt' created")
except IOError as e:
    print(f"error copying file: {e}")

time.sleep(1)
try:
    os.rename("destination.txt", "renamed_file.txt")
    print("rename successful: 'destination.txt' -> " \
    "'renamed_file.txt'")
except FileNotFoundError:
    print("error: file to rename not found")

time.sleep(1)
try:
    os.remove("renamed_file.txt")
    print("delete successful: 'renamed_file.txt' removed")
    
    os.remove("source.txt")
    print("cleanup: 'source.txt' removed")
except FileNotFoundError:
    print("error: file to delete not found")
except PermissionError:
    print("error: permission denied")