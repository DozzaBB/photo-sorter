from os import walk, path
import imagehash
from PIL import Image
import json

root = "c:/where do i store my photos"
allresults = []

for (rootdir, dirs, files) in walk(root):
    for file in files:
        filepath = path.join(rootdir, file)
        # print(filepath)
        if filepath.endswith("jpeg") or filepath.endswith("jpg"):
            filehash = imagehash.phash(Image.open(filepath))
            allresults.append({
                "path": filepath,
                "hash": filehash,
                "size": path.getsize(filepath)
            })

export = {}
count = 0
for index, result in enumerate(allresults):
    rest = allresults[index+1:]
    for result2 in rest:
        dist = (result["hash"] - result2["hash"])
        if dist < 20:
            print(f""""{result['path']}" ({result['size']}), "{result2['path']}" ({result2['size']}), {dist}""")
            export[str(count)] = [result['path'], result2['path']]
            count += 1

json.dump(export, open("photos.json", "w"))
