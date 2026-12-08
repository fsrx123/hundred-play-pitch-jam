import os
TEXT = """Name: Second-Hand Time Machine
Hook: You buy a broken time machine at a flea market that only jumps 60 seconds, and every jump rewrites the room around you.
Core loop: In the first 30 seconds you grab one object, jump back, and use it to stop the accident you just caused.
Why replay: Each run deals a new broken machine, a new accident, and a new room layout, so no two fixes play the same."""
def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)
    print(TEXT)
if __name__ == "__main__":
    main()
