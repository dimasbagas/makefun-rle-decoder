import re
import sys

PAIR = re.compile(r"([a-z])(\d+)")


def decode(line):
    return "".join(ch * int(n) for ch, n in PAIR.findall(line))


def main():
    assert decode("a3b2c1") == "aaabbc"
    line = sys.stdin.readline().strip()
    sys.stdout.write(decode(line))


if __name__ == "__main__":
    main()
