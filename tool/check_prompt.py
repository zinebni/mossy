import json

path = r"C:\Users\pc\.gemini\antigravity\brain\07164056-9996-4a37-9e80-c2c6b1ac90c1\.system_generated\logs\transcript.jsonl"
with open(path, 'r', encoding='utf-8') as f:
    for line in f:
        data = json.loads(line)
        content = data.get('content', '')
        if 'rapport latex' in content.lower():
            print("--- FOUND PROMPT ---")
            print(content)
