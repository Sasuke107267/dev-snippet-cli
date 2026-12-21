import json
import sys
from pathlib import Path

DATA_FILE = Path("snippets.json")

def load_snippets():
    if not DATA_FILE.exists():
        return {}
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))

def save_snippets(snippets):
    DATA_FILE.write_text(json.dumps(snippets, indent=2), encoding="utf-8")

def main():
    if len(sys.argv) < 2:
        print("Usage: python app.py [add|get|list] [name] [code]")
        return

    command = sys.argv[1]
    snippets = load_snippets()

    if command == "add" and len(sys.argv) >= 4:
        name, code = sys.argv[2], " ".join(sys.argv[3:])
        snippets[name] = code
        save_snippets(snippets)
        print(f"Saved snippet: '{name}'")
    elif command == "get" and len(sys.argv) == 3:
        name = sys.argv[2]
        print(snippets.get(name, f"Snippet '{name}' not found."))
    elif command == "list":
        for name in snippets:
            print(f"- {name}")
    else:
        print("Invalid arguments.")

if __name__ == "__main__":
    main()
