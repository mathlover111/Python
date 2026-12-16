import shutil,pathlib
file = str(input("Enter the file path: "))
copyFile = str(input("Enter the destination path: "))
path = pathlib.Path.cwd()
if path.exists()==True:
    print("The path exists")
else:
    is_Success = shutil.copy(file, copyFile)
    print("copy:{}".format(is_Success))

    is_Move = shutil.move(copyFile, "D:\\")
    print("move:{}".format(is_Move))
