import os
ENTRY = (
    "Restart required. I was ready on Tuesday, but I waited for your 10 a.m. client demo; some updates need witnesses."
)

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
