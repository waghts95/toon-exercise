from toon import encode, decode
data = {
    "users": [
        {"id": 1, "name": "Alice", "age": 30},
        {"id": 2, "name": "Bob",   "age": 25},
    ]
}

# Encode to TOON
toon_text = encode(data)
print("TOON output:\n", toon_text)

# Decode back to Python
decoded = decode(toon_text)
print("\nDecoded object:\n", decoded)
