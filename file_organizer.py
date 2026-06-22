import os    #for checking folders
import shutil     #for moving and creating files

#dic for file types
file_types = {
    "Documents": [".pdf", ".docx", ".txt", ".doc"],
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Videos": [".mp4", ".mov", ".avi"],
    "Audio": [".mp3", ".wav"],
    "Code": [".py", ".js", ".html", ".css"],
    "Archives": [".zip", ".rar"],
}
#func for getting category
def get_category(extension):
    for category, extensions in file_types.items():
        if extension in extensions:
            return category
    return "Others"
#func for organizing folders
def organize_folder(folder_path):
    files = os.listdir(folder_path)    #gives list of things inside folder
    for file_name in files:         #loops through files
        file_path = os.path.join(folder_path, file_name)  #joins filename and path
        if os.path.isdir(file_path):  #checks if its folder instead of file
            continue
        extension = os.path.splitext(file_name)[1]    #slits filename into name and extension
        category = get_category(extension)
        #destination of file
        dest_folder = os.path.join(folder_path, category)
        dest_path = os.path.join(dest_folder, file_name)
        os.makedirs(dest_folder, exist_ok=True)  #makes new folder
        shutil.move(file_path, dest_path)    #moves the file
        print(f"Moved '{file_name}' → {category}/")
#main func
def main():
    folder_path = input("Enter folder path to organize: ")
    organize_folder(folder_path)
main()
    
    
