"""64-Maze Blitz: fastest BFS solver (pure stdlib).

Reads a batch of mazes from /input/<id>.in, writes one shortest-path
length per maze to /output/<id>.out. Falls back to stdin -> stdout when
/input holds no .in file (the listing's sample check).

Speed: flat grid padded with walls, single integer cell indices, a
bytearray for visited flags with walls pre-marked (one check per
neighbour), a plain list as the FIFO queue (head pointer), BFS layer by
layer with early exit on reaching 'E'. On large grids a bounded probe
BFS from 'E' (<=512 cells) runs first: it answers short paths at once
and proves -1 immediately when 'E' sits in a small sealed pocket,
without ever exploring the big open area; otherwise the plain BFS
from 'S' runs, having wasted at most ~512 expansions.
"""

import os
import sys

_TABLE = bytes(1 if i == 35 else 0 for i in range(256))  # ord('#') -> 1
_PROBE_LIMIT = 512
_PROBE_MIN_CELLS = 4096


def bfs_plain(grid, w, start, end):
    """Shortest 4-directional path length from start to end, or -1."""
    seen = grid.translate(_TABLE)
    seen[start] = 1
    q = [start]
    append = q.append
    head = 0
    dist = 0
    while head < len(q):
        dist += 1
        end_of_layer = len(q)
        while head < end_of_layer:
            u = q[head]
            head += 1
            v = u - 1
            if not seen[v]:
                if v == end:
                    return dist
                seen[v] = 1
                append(v)
            v = u + 1
            if not seen[v]:
                if v == end:
                    return dist
                seen[v] = 1
                append(v)
            v = u - w
            if not seen[v]:
                if v == end:
                    return dist
                seen[v] = 1
                append(v)
            v = u + w
            if not seen[v]:
                if v == end:
                    return dist
                seen[v] = 1
                append(v)
    return -1


def bfs(grid, w, start, end):
    """Shortest path, with a bounded probe from the end on large grids."""
    if len(grid) <= _PROBE_MIN_CELLS:
        return bfs_plain(grid, w, start, end)
    seen_b = grid.translate(_TABLE)
    seen_b[end] = 1
    qb = [end]
    hb = 0
    dist = 0
    probed = 1
    while hb < len(qb) and probed <= _PROBE_LIMIT:
        dist += 1
        end_of_layer = len(qb)
        while hb < end_of_layer:
            u = qb[hb]
            hb += 1
            v = u - 1
            if not seen_b[v]:
                if v == start:
                    return dist
                seen_b[v] = 1
                probed += 1
                qb.append(v)
            v = u + 1
            if not seen_b[v]:
                if v == start:
                    return dist
                seen_b[v] = 1
                probed += 1
                qb.append(v)
            v = u - w
            if not seen_b[v]:
                if v == start:
                    return dist
                seen_b[v] = 1
                probed += 1
                qb.append(v)
            v = u + w
            if not seen_b[v]:
                if v == start:
                    return dist
                seen_b[v] = 1
                probed += 1
                qb.append(v)
    if hb >= len(qb):
        return -1
    return bfs_plain(grid, w, start, end)


def solve(data):
    """Parse the whole batch (bytes) and return the answer lines."""
    toks = data.split()
    t = int(toks[0])
    pos = 1
    out = []
    for _ in range(t):
        r = int(toks[pos])
        c = int(toks[pos + 1])
        pos += 2
        w = c + 2
        # Flat grid padded with walls on every side.
        grid = bytearray(b'#' * ((r + 2) * w))
        base = w
        for i in range(r):
            row = toks[pos]
            pos += 1
            grid[base:base + c] = row
            base += w
        start = grid.find(b'S')
        end = grid.find(b'E')
        out.append(str(bfs(grid, w, start, end)))
    return out


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    in_file = None
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    for name in names:
        if name.endswith('.in'):
            in_file = name
            break
    if in_file is not None:
        with open(os.path.join(in_dir, in_file), 'rb') as f:
            data = f.read()
        answers = solve(data)
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, in_file[:-3] + '.out')
        with open(out_path, 'wb') as f:
            f.write(('\n'.join(answers) + '\n').encode())
    else:
        data = sys.stdin.buffer.read()
        answers = solve(data)
        sys.stdout.write('\n'.join(answers) + '\n')


if __name__ == '__main__':
    main()
