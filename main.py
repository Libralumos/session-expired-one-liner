import os
LINE = "Your session has expired. Please log in again — you were gone for 14 minutes, but the app missed you so much it forgot you entirely."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
if __name__ == "__main__":
    main()
