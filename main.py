import os, sys

# Walls and row-end newlines pre-marked as visited, in C, via translate.
BLOCKED = bytes(1 if i in (35, 10) else 0 for i in range(256))

def shortest(block):
    # Flat BFS over the raw bytes: the newline at each row end acts as a
    # wall, so neighbours are +-1 and +-stride with no row/column math.
    data = block.replace(b"\r\n", b"\n").strip(b"\n")
    if not data:
        return -1
    nl = data.find(b"\n")
    stride = (nl + 1) if nl >= 0 else len(data) + 1
    start = data.find(b"S")
    goal = data.find(b"E")
    if start < 0 or goal < 0:
        return -1
    seen = bytearray(data.translate(BLOCKED))
    seen[start] = 1
    frontier = [start]
    dist = 0
    size = len(data)
    while frontier:
        dist += 1
        nxt = []
        append = nxt.append
        for cell in frontier:
            nb = cell - 1
            if nb >= 0 and not seen[nb]:
                if nb == goal:
                    return dist
                seen[nb] = 1; append(nb)
            nb = cell + 1
            if nb < size and not seen[nb]:
                if nb == goal:
                    return dist
                seen[nb] = 1; append(nb)
            nb = cell - stride
            if nb >= 0 and not seen[nb]:
                if nb == goal:
                    return dist
                seen[nb] = 1; append(nb)
            nb = cell + stride
            if nb < size and not seen[nb]:
                if nb == goal:
                    return dist
                seen[nb] = 1; append(nb)
        frontier = nxt
    return -1

def main():
    names = []
    if os.path.isdir("/input"):
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
    if names:
        data = open("/input/" + names[0], "rb").read()
    else:
        data = sys.stdin.buffer.read()
    blocks = data.replace(b"\r\n", b"\n").split(b"\n\n")
    answers = [str(shortest(b)) for b in blocks if b.strip(b"\n")]
    text = "\n".join(answers) + ("\n" if answers else "")
    if names:
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + names[0][:-3] + ".out", "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)

main()
