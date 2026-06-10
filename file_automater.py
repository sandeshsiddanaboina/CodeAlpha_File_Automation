import os
import shutil

def automate_file_movement():
    print("=======================================")
    print("    CodeAlpha File Organizer Script    ")
    print("=======================================")

    # Define directories (Adjust these paths or use local script paths)
    source_directory = "./source_folder"
    destination_directory = "./organized_jpgs"

    # Creating mockup directories locally if they don't exist yet
    if not os.path.exists(source_directory):
        os.makedirs(source_directory)
        # Creating a dummy jpg file inside source folder for testing demonstration
        with open(os.path.join(source_directory, "sample_image.jpg"), "w") as f:
            f.write("dummy image data")
        print(f"ℹ️ Created missing '{source_directory}' folder along with a test sample file.")

    if not os.path.exists(destination_directory):
        os.makedirs(destination_directory)

    moved_files_count = 0

    # Iterating through files in the source directory
    try:
        for filename in os.listdir(source_directory):
            # Target files ending with .jpg extension
            if filename.lower().endswith('.jpg'):
                source_path = os.path.join(source_directory, filename)
                destination_path = os.path.join(destination_directory, filename)
                
                # Move files safely
                shutil.move(source_path, destination_path)
                print(f"🚚 Moved: {filename} ➔ {destination_directory}/")
                moved_files_count += 1
        
        print("---------------------------------------")
        print(f"✅ Automation completed successfully! Total .jpg files moved: {moved_files_count}")
    
    except Exception as e:
        print(f"❌ An error occurred during automation: {e}")

if __name__ == "__main__":
    automate_file_movement()