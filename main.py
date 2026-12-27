import os

ENTRY = "19 cups Sunday, one cold rinse, no descaling since March \u2014 and at 6:47 Monday you tap me like an elevator button. Slower."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
