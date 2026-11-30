name = ("A1", "A2", "A3", "A4", "A5")
print(name)

print(name.count("A1"))
name.index("A3")
# name.append("A6")  # This will raise an AttributeError since tuples are immutable
# print(name.index("A3"))