# One Line: The Funniest Excuse for Being Late to Work — smart speakers argue over whether you're really needed at the office, so you wait.
"""One Line: The Funniest Excuse for Being Late to Work."""

def main():
    import os

    os.makedirs("/output", exist_ok=True)
    excuse = "My smart speakers were having an argument about whether the office really needs me today"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(excuse + "\n")


if __name__ == "__main__":
    main()
