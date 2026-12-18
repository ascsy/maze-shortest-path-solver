import os

# Byte translation for the monotone-path check: wall -> 0, anything else -> 1.
_OPEN_TABLE = bytes(0 if i == 35 else 1 for i in range(256))


def _monotone(chunk, cols, sr, sc, er, ec):
    """True if a shortest (Manhattan-length) path exists.

    Such a path only moves toward E, so reachable cells can be swept row by
    row: a row inherits the previous row's reachable columns (vertical moves)
    and then closes horizontally in the direction of E.  Each row is one big
    integer with one byte per column, so the sweep is mostly C-speed work.
    Returning False only means "not proved"; the caller falls back to BFS.
    """
    stride = cols + 1
    dr = 1 if er > sr else -1
    dc = 1 if ec > sc else -1
    reach = 1 << (8 * (cols - 1 - sc))
    target_bit = 1 << (8 * (cols - 1 - ec))
    steps = 0
    rows = range(sr, er + dr, dr) if er != sr else (sr,)
    for r in rows:
        row = chunk[r * stride:r * stride + cols]
        open_mask = int.from_bytes(row.translate(_OPEN_TABLE), "big")
        if r != sr:
            reach &= open_mask
            if not reach:
                return False
        if ec != sc:
            while True:
                if dc > 0:
                    grown = reach | ((reach >> 8) & open_mask)
                else:
                    grown = reach | ((reach << 8) & open_mask)
                if grown == reach:
                    break
                reach = grown
                steps += 1
                if steps > 8000:
                    return False
    return bool(reach & target_bit)


def _expand(front, grid, width, mark, other):
    """Expand one BFS level; return the new frontier, or None on meeting."""
    new = []
    append = new.append
    for p in front:
        n = p - 1
        v = grid[n]
        if v == 46:  # '.'
            grid[n] = mark
            append(n)
        elif v == other:
            return None
        n = p + 1
        v = grid[n]
        if v == 46:
            grid[n] = mark
            append(n)
        elif v == other:
            return None
        n = p - width
        v = grid[n]
        if v == 46:
            grid[n] = mark
            append(n)
        elif v == other:
            return None
        n = p + width
        v = grid[n]
        if v == 46:
            grid[n] = mark
            append(n)
        elif v == other:
            return None
    return new


def solve_maze(chunk):
    nl = chunk.find(b"\n")
    cols = nl if nl != -1 else len(chunk)
    stride = cols + 1
    rows = (len(chunk) + 1) // stride
    sr, sc = divmod(chunk.find(b"S"), stride)
    er, ec = divmod(chunk.find(b"E"), stride)
    manhattan = abs(er - sr) + abs(ec - sc)
    if manhattan == 1:
        return 1
    walls = chunk.count(b"#")
    if walls == 0:
        return manhattan
    if walls * 8 < rows * cols and _monotone(chunk, cols, sr, sc, er, ec):
        return manhattan

    # Pad with a wall border so neighbour steps need no bounds checks.
    # The grid itself carries the visited marks: 1 from S, 2 from E.
    width = cols + 2
    wall_row = b"#" * width
    grid = bytearray(
        wall_row + b"#" + b"##".join(chunk.split(b"\n")) + b"#" + wall_row
    )
    start = (sr + 1) * width + sc + 1
    target = (er + 1) * width + ec + 1
    grid[start] = 1
    grid[target] = 2
    front_s = [start]
    front_t = [target]
    depth_s = 0
    depth_t = 0
    # Bidirectional BFS, one whole level at a time, always expanding the
    # smaller frontier.  The first step onto a cell the other side has
    # reached closes a shortest path of depth_s + depth_t moves: any
    # shorter path would have crossed between the two visited sets in an
    # earlier level.
    while front_s and front_t:
        if len(front_s) < len(front_t) or (
            len(front_s) == len(front_t) and depth_s <= depth_t
        ):
            depth_s += 1
            front_s = _expand(front_s, grid, width, 1, 2)
            if front_s is None:
                return depth_s + depth_t
        else:
            depth_t += 1
            front_t = _expand(front_t, grid, width, 2, 1)
            if front_t is None:
                return depth_s + depth_t
    return -1


def main():
    if os.path.isdir("/input"):
        name = os.listdir("/input")[0]
        with open(os.path.join("/input", name), "rb") as fh:
            data = fh.read()
        stem = name[:-3] if name.endswith(".in") else name
        out_path = os.path.join("/output", stem + ".out")
    else:
        import sys

        data = sys.stdin.buffer.read()
        out_path = None
    answers = [str(solve_maze(maze)) for maze in data.strip().split(b"\n\n")]
    text = "\n".join(answers) + "\n"
    if out_path is None:
        import sys

        sys.stdout.write(text)
    else:
        with open(out_path, "w") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
