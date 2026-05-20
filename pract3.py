import os   # import os module

# specify directory path (you can change it)
path = "/"

# get list of files and folders
contents = os.listdir(path)

# print each item
for item in contents:
    print(item)