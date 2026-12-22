ENTRY = "Since December 1st I've held 63 ornaments, 400 lights and a star nobody straightened. At 6 a.m. you unplugged me for the coffee maker."


def main():
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
