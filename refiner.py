import os


def refine_folder(folder_path,extension):
    try:
        os.chdir(folder_path)

        for file in os.listdir():
            if file.endswith(extension):
                os.remove(file)
                print(f"Removed: {file}")
    except Exception as e:
        print(f"An error occurred: {e}")

path = "D://backup"
ex = '.ipynb'

refine_folder(path,ex)
