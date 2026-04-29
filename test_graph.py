import json

# Buka file concepts.json
with open('concepts.json', 'r') as f:
    data = json.load(f)

# Tampilkan daftar konsep
print("Daftar konsep di MindSeek:")
for konsep in data['concepts']:
    print(f"- {konsep['id']}: {konsep['name']} (kelas {konsep['grade']})")