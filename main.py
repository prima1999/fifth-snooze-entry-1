import os

LINES = [
    "Last night: 'gym at dawn, no excuses.' Dawn arrived,",
    "watched you hit snooze five times,",
    "and left a note: 'tell him I tried.'",
]

def main():
    text = " ".join(LINES)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
