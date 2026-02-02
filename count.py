import json
a = json.load(open("photos.json", "r"))

map2 = {}

for key in a.keys():
    if len(a[key]) == 2 and (("Assorted" in a[key][0]) or ("Assorted" in a[key][1])):
        # doesnt count
        pass
    else:
        map2[key] = a[key]

json.dump(map2, open("refined.json", "w"))