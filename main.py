import os

# The whole entry: one line naming the day the world ends and a short funny reason.
LINE = (
    "The world ends Wednesday, April 7th, 2027, 9:15 a.m., when the universe's "
    "last Wi-Fi router reboots to install an update pending since the Big Bang, "
    "and the support queue just plays hold music."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
