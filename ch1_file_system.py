import os
print(os.getcwd()) #which directory we are working in
print(os.listdir("."))
# list all file and folder and you can iterate upon 
for file in os.listdir("./alam"):
    print(file)
path=os.path.join(os.getcwd(),"data.txt")
print(path)
if os.path.exists(path):
    print("os.path")

print(os.path.isdir("./"))
os.makedirs(path,exist_ok=True)
# ----------------now done this part-----------------------------