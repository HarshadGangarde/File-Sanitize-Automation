#-------------------------------------------------------------------
#
#  File name   : AutoFileSanitize.py
#  Description : Automated script to scan directories and remove 
#                empty (zero-byte) files with logging support.
#  Author      : Harshad Ashok Gangarde
#  Date        : 20/07/2026
#
#-------------------------------------------------------------------

import sys
import os
import time
import schedule

#-------------------------------------------------------------------
# Function Name : DirectoryScanner()
# Description   : Traverses the given directory,counts total files,
#                 removes empty files, and records the results in
#                 a log file.    
#-------------------------------------------------------------------

def DirectoryScanner(DirName):
    Border = "-" * 55
    timestamp = time.ctime()

    # Create log file name with formatted timestamp
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)

    Logfilename = os.path.join(log_dir, "AutoFileSanitize%s.log" % timestamp)
    Logfilename = Logfilename.replace(" ", "_").replace(":", "_")

    try:
        # Open log file in write mode
        with open(Logfilename, "a") as fobj:

            fobj.write(Border + "\n")
            fobj.write("This is a Log File created by File Sanitize Automation\n")
            fobj.write("This is a Directory cleaner script\n")
            fobj.write(Border + "\n")

            Ret = False

            # Validate if path exists
            Ret = os.path.exists(DirName)
            if(Ret == False):
                print("There is no such Directory")
                return

             # Validate if path is a directory
            Ret = os.path.isdir(DirName)
            if(Ret == False):
                print("It is not a Directory")
                return

            FileCount = 0
            EmptyFileCount = 0

            # Walk through directory recursively
            for FolderName, SubFolder, FileName in os.walk(DirName):

                for fname in FileName:
                    FileCount += 1

                    # Construct full file path
                    filepath = os.path.join(FolderName, fname)

                     # Check if file is empty (0 bytes)
                    if os.path.getsize(filepath) == 0:
                        EmptyFileCount += 1
                        try:
                            os.remove(filepath)     # Delete empty file
                        except Exception as e:
                            print("Unable to delete:", filepath)

            # Write summary to log file
            fobj.write("Total files Scanned : " + str(FileCount) + "\n")
            fobj.write("Total Empty files Found : " + str(EmptyFileCount) + "\n")
            fobj.write("This Log file is created at : " + timestamp + "\n")
            fobj.write(Border + "\n")

            print(f"Scanned: {FileCount}, Deleted: {EmptyFileCount}")

    except Exception as e:
        print(f"Unable to delete {filepath} : {e}")

#-------------------------------------------------------------------
# Function Name : main()
# Description   : Entry point of the program. It validates command-
#                 line arguments, displays the program banner, and 
#                 schedules the DirectoryScanner() function to run 
#                 at regular intervals (every 1 hour). It keeps the 
#                 program running continuously to execute scheduled 
#                 tasks.
# Input         : Command-line argument (directory path)
# Output        : None
#-------------------------------------------------------------------

def main():
    Border = "-" * 50
    print(Border)
    print("------------ File Sanitize Automation ------------")
    print(Border)

    # Validate number of command-line arguments
    if len(sys.argv) != 2:
        print("Invalid No. of Argument")
        print("Please specify the name of Directory")
        return

    # Schedule DirectoryScanner to run every minutes (we can also run in hours)
    schedule.every(1).minutes.do(DirectoryScanner, sys.argv[1])       #(For testing purpose)

    #schedule.every(1).hour.do(DirectoryScanner, sys.argv[1])

    # Infinite loop to keep scheduler running
    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        print("Scheduler stopped by user")

# Entry point of the script
if __name__ == "__main__":
    main()