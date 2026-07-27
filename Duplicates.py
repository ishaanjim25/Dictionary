sd = {
    "id1": {"name":"Ishaan","class":"v","subjects":"Maths,English,Science"},
    "id2": {"name":"Ryan","class":"v","subjects":"Maths,English,Science"},
    "id3": {"name":"Ishaan","class":"v","subjects":"Maths,English,Science"},
    "id4": {"name":"Isa","class":"v","subjects":"Maths,English,Science"},
} 
result = {}
seen_keys = []

for s,d in sd.items():
    uk = (d["name"],d["class"],d["subjects"])
    if uk not in seen_keys:
        seen_keys.append(uk)
        result[s] = d
for k,v in result.items():
    print(k ,":",v)

