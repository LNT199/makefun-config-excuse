import os

# Beats for the one-line excuse.
setup = "Hello World needed 400 lines because Priya, our on-call, refuses to greet anyone without a rollback plan"
closer = " — she signed line 387 herself."

entry = setup + closer


def output_path():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if target.endswith(".txt"):
        return target
    return os.path.join(target, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)
    print(len(entry))


if __name__ == "__main__":
    main()
