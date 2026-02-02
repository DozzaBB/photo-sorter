from PIL import Image, ExifTags
from os import walk, path
import json

root = "c:/where do i store my photos"
allresults = []

def get_date_taken(photopath):
    try:
        exif = Image.open(photopath).getexif()
        dat = [x for x in exif.items()]
        if exif:
            if 306 in exif:
                date = exif[306]
            elif 0x9003 in exif:
                date = exif[0x9003]
            elif 0x9004 in exif:
                date = exif[0x9003]
            else:
                return None
            # round all dates to the nearest x seconds
            date = date[:len(date)-3]
            return date
    except:
        return None

dataraw: dict[str, list] = {}

count = 1

for (rootdir, dirs, files) in walk(root):
    for file in files:
        filepath = path.join(rootdir, file)
        # print(filepath)
        if filepath.endswith("jpeg") or filepath.endswith("jpg") or filepath.endswith("png"):
            count += 1
            date_taken = get_date_taken(filepath)
            if date_taken is None: continue
            #nullish coallesce
            if date_taken not in dataraw:
                dataraw[date_taken] = []
            #add in date bitch...
            dataraw[date_taken].append(filepath)
            print(f"processed {count}")

keepingkeys = []
for key in dataraw.keys():
    if len(dataraw[key]) != 1:
        keepingkeys.append(key)
        
data = {}
vals = []

for key in keepingkeys:
    data[key] = dataraw[key]
    vals.append(f"{str(len(data[key])).zfill(3)}_{key}")

vals.sort(reverse=True)






json.dump(data, open("photos.json", "w"))
