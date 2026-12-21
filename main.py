import os

LINE = (
    "Porch report: neighbor's cat is back, mailman waved first, "
    "and Grandma has vetoed the motorcycle again. "
    "Rebel status: recliner. Love, Grandpa"
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
