import os

def organize_files():
    # Get the target directory from the user
    folder_path = input("Enter the path of the folder you want to organize: ")
    
    # Check if the directory actually exists to prevent crashes
    if not os.path.exists(folder_path):
        print("Error: The specified folder path does not exist!")
        return

    # List all items in the directory
    files = os.listdir(folder_path)
    extension_input = input("Enter the file extension to organize (e.g., 'pdf' or '.pdf'): ")

    def move_file(file_name):
        full_path = os.path.join(folder_path, file_name)
        
        # Ensure we are only moving files, not folders, and match the extension
        if os.path.isfile(full_path) and file_name.endswith(extension_input):
            # Normalize extension input by removing any leading dots
            folder_name = extension_input.strip('.')
            new_folder_path = os.path.join(folder_path, folder_name)
            
            # Create the destination folder if it doesn't exist
            if not os.path.exists(new_folder_path):
                os.makedirs(new_folder_path)
                
            # Move the file into the new folder
            os.rename(full_path, os.path.join(new_folder_path, file_name))

    # Iterate through all files and organize them
    for file in files:
        move_file(file)
        
    print("Optimization complete! Files have been successfully organized.")

# Execute the function
if __name__ == "__main__":
    organize_files()