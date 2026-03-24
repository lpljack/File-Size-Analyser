import os
checkSubs = False

def size_check(path):
    files = []
    if checkSubs:
        for root, dirs, filenames in os.walk(path):
            for name in filenames:

                size = os.path.getsize(f"{root}/{name}")
                if size < 1024:
                    unit = "Bytes"
                elif size > 1024 and size < 1024**2:
                    size = size / 1024
                    unit = "KB"
                elif size > 1024**2 < 1024**3:
                    size = size / 1024**2
                    unit = "MB"
                elif size > 1024**3 < 1024**4:
                    size = size / 1024**3
                    unit = "GB"
                elif size > 1024**4 < 1024**5:
                    size = size / 1024**4
                    unit = "TB"
                size = round(size, 1)
                files.append(f"{root}/{name}: {size} {unit}")
        return files
    else:
        for file in os.listdir(path):
            if os.path.isdir(f"{path}/{file}") :
                continue
            filename = os.path.basename(file)
            size = os.path.getsize(f"{path}/{filename}")
            if size < 1024:
                unit = "Bytes"
            elif size > 1024 and size < 1024 ** 2:
                size = size / 1024
                unit = "KB"
            elif size > 1024 ** 2 < 1024 ** 3:
                size = size / 1024 ** 2
                unit = "MB"
            elif size > 1024 ** 3 < 1024 ** 4:
                size = size / 1024 ** 3
                unit = "GB"
            elif size > 1024 ** 4 < 1024 ** 5:
                size = size / 1024 ** 4

                unit = "TB"

            size = round(size, 1)
            files.append(f"{path}/{filename}: {size} {unit}")
        return files

path = input("\nEnter the full file path or \npress # to learn how to find it: ")
if path == "#":
    os.system("clear")

    print(
        "\nStep 1. Open file explorer and locate the folder you would like to rename\n        If you already have the folder on the desktop, simply open the folder")
    print(
        "\nStep 2. At the top of the screen, the path will be displayed in bar above the contents of the folder\n        The full path may not display until clicked, if that is the case simply click the bar where it says the name of the folder you are in")
    print(
        "\nStep 3. Click to select the full path (This should begin with C: on windows, this program was written for windows)\n        Copy this path and paste it below, if there are any issues please  contact me directly <3")
    print(
        "\nImportant note: This program was written for windows\n                and will not run on any Unix OS\n\n")
    path = input("\nPlease paste the path here: ").lower()

os.system("clear")
checkSubs = input("\nCheck Subdirectories? yes/no: ").lower()
if checkSubs == "yes":
    checkSubs = True
elif checkSubs == "no":
    checkSubs = False
print(checkSubs)
while checkSubs != True and checkSubs != False:
    if checkSubs == "yes":
        checkSubs = True
    elif checkSubs == "no":
        checkSubs = False
    else:
        checkSubs = input("\nPlease choose yes or no: ").lower()

os.system("clear")
files = size_check(path)

print()
for file in files:
    print(file)