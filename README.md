# File Size Analyser

## Overview
A lightweight utility that scans a given directory and optionally, its subdirectories and gets the full path and size of each file:

## Features
- Optionally scans subdirectories
- Prints the path and size of each file
  **Technically this will scan the disk if you tell it to, please use caution as the program may have unintended outcomes
  or result in the program crashing (this will not harm any data)**
- File data and extension are preserved, the script only reads file data

## Coming soon
- proper disk scan implementation

## How to use
1. Right-click the .zip folder and press extract.
2. Double click to run File_Size_Analyser.exe
3. A terminal window will open, and you will be met with a prompt
4. Locate the folder you would like to work in and copy and paste the **FULL PATH** in response.
   e.g. C:\\Users\\user\\path\\to\\your\\folder
6. Choose whether to check subdirectories
6. The program will scan every file in the given directory and its subdirectories
7. The program will print the full path and size of every file in the terminal window

## Notes
- **Please ensure path is correct to avoid working in the wrong directory.**
- This program will not scan parent directories
- This program will not run on unix
- The raw .py file is available to view (Python must be installed).
- Any bugs or feedback feel free to contact me :)
