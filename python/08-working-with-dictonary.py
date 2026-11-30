d1 = {"name": "Alice", "age": 30, "city": "New York"}
d2 = {"name": "Bob", "age": 25, "city": "Los Angeles"}
# Accessing values
print(d1["name"])  # Output: Alice
print(d2.get("age"))  # Output: 25
print(d2.get("country", "USA"))  # Default value if key not found
# Adding/Updating values
d1["age"] = 31  # Update age
d2["country"] = "USA"  # Add new key-value pair
# Deleting values
print(d1.pop("city"))  # Output: New York
d1.popitem()  # Removes and returns an arbitrary item
print(d1)
