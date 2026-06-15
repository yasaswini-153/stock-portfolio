"""
Task Automation Using Python Scripts
Simple File Organizer
"""

import os
import shutil

# Get folder path from user
path = input("Enter Folder Path: ")

# Read all files in the folder
files = os.listdir(path)

for file in files:
    source = os.path.join(path, file)

    # Check if it is a file
    if os.path.isfile(source):
        filename, extension = os.path.splitext(file)

        if extension:
            folder_name = extension[1:].lower() + "_files"
            folder_path = os.path.join(path, folder_name)

            # Create folder if it doesn't exist
            os.makedirs(folder_path, exist_ok=True)

            destination = os.path.join(folder_path, file)

            # Move file to corresponding folder
            shutil.move(source, destination)

print("Files Organized Successfully!")