import os
import hashlib
import json



somepath = "C:/where do i store my photos"

def hashfile(fn):
    with open(fn, "rb") as f:
        data = f.read()
        return hashlib.sha1(data).hexdigest()

mapp: dict[str,list[str]] = {}

count = 0

for root, dirs, files in os.walk(somepath):
    total = len(files)
    for name in files:
        full = os.path.join(root, name)
        count += 1
        print(f"{count} {full}")
        filehash = hashfile(full)
        if filehash not in mapp:
            mapp[filehash] = []
        mapp[filehash].append(full)

mapp2 = {}

for key in mapp.keys():
    # ignore specifically duplicated pictures
    if len(mapp[key]) == 2 and (("Assorted" in mapp[key][0]) or ("Assorted" in mapp[key][1])):
        # doesnt count
        pass
    elif len(mapp[key]) > 1:
        mapp2[key] = list(set(mapp[key]))

json.dump(mapp2, open("photos.json", "w"))
#    for name in dirs:
#       print(os.path.join(root, name))


