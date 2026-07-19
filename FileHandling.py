# File Handling
from pathlib import Path
import os



def createfile():
    try: 
        name = input("please tell your file name :- ")
        # pass
        path = Path(name)
        if not path.exists():
            with open(path,"w") as fs:
                data = input("what you want to write :- ")
                fs.write(data)
            print("File created successfully")
        else:
            print("Error FIle Name already exists")
    except Exception as err:
        print(f"an error occured as {err}")
    
def readfile():
    try:
        name = input("please tell your file name :- ")
        path = Path(name)   
        if path.exists():
            with open(path,"r") as fs:
                data = fs.read()
                print(f"Your FFile data is: {data}")
        else:
            print("File not found")
    except Exception as err:
        print(f"an error occured as {err}")

def updatefile():
    try:
        name = input("please tell your file name :- ")
        path = Path(name)

        if path.exists():
            print("Operation :")
            print("1 for rename")
            print("2 for append")
            print("3 for overwrite")
            print("4 for overwrite with new data")

            choice = int(input("Enter your choice : "))

            if choice == 1:
                newname = input("please tell your new file name :- ")
                newpath = Path(newname)

                if not newpath.exists():
                    path.rename(newpath)
                    print(f"File renamed to {newname}")
                else:
                    print("Error: File already exists")

            elif choice == 2:
                with open(path, "a") as fs:
                    data = input("what you want to write :- ")
                    fs.write(data)
                print("File updated successfully")

            elif choice == 3:
                with open(path, "w") as fs:
                    data = input("what you want to write :- ")
                    fs.write(data)
                print("File updated successfully")

            elif choice == 4:
                with open(path, "w") as fs:
                    data = input("what you want to write :- ")
                    fs.write(data)
                print("File updated successfully")

            else:
                print("Invalid Choice")

        else:
            print("File not found")

    except Exception as err:
        print(f"an error occured as {err}")
        
def deletefile():
    try:
        name = input("please tell your file name :- ")
        path = Path(name)
        if path.exists():
            os.remove(path)
            print("File deleted successfully")
        else:
            print("File not found")
    except Exception as err:
        print(f"an error occured as {err}")

print("Press 1 for creating a file : ")
print("Press 2 for reading a file : ")
print("Press 3 for updating a file : ")
print("Press 4 for deleting a file : ")
# print("Press 1 for creating a file : ")

a = int(input("\nTell 1,2,3,4 any : "))

if a==1:
    createfile()
if a==2:
    readfile()
if a==3:
    updatefile()
if a==4:
    deletefile()


