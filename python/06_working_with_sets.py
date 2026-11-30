name = {"A1","A2","A3","A4"}
print(name)

name.add("A5")
print("Set after adding A5:", name)

name.remove("A2")
print("Set after removing A2:", name)

# name[0] = "B1"  # This will raise an error since sets do not support indexing
# print("Set after trying to modify first element to B1:", name)
