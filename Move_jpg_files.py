import os
import shutil

# Source folder path
source_folder = "C:/Users/YourName/Pictures"

# Destination folder path
destination_folder = os.path.join(source_folder, "JPG_Files")

# Create new folder if it does not exist
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

# Move all .jpg files
for file_name in os.listdir(source_folder):

    if file_name.endswith(".jpg"):
        
        source_path = os.path.join(source_folder, file_name)
        destination_path = os.path.join(destination_folder, file_name)

        shutil.move(source_path, destination_path)

        print(f"Moved: {file_name}")

print("All .jpg files moved successfully!")