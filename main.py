import os
import sys

# translate table: '#' (35) -> 0 (wall), every other byte -> 1 (open, unvisited)
OPEN_TABLE = bytes([0 if i == 35 else 1 for i in range(256)])


def solve(data):
    lines = data.split(b"\n")
    t = int(lines[0])
    idx = 1
    out = []
    for _ in range(t):
        parts = lines[idx].split()
        r = int(parts[0])
        c = int(parts[1])
        idx += 1
        w = c + 2
        n = (r + 2) * w
        grid = bytearray(b"#" * n)
        base = w + 1
        for i in range(r):
            grid[base + i * w:base + i * w + c] = lines[idx]
            idx += 1
        s = grid.index(83)
        e = grid.index(69)
        dist = list(grid.translate(OPEN_TABLE))
        dist[s] = 2
        dist[e] = -2
        qs = [s]
        qe = [e]
        qsa = qs.append
        qea = qe.append
        hs = 0
        he = 0
        fs = 1
        fe = 1
        ds = 0
        de = 0
        best = 0
        pick_s = True
        ans = -1
        while True:
            if fs < fe or (fs == fe and pick_s):
                pick_s = False
                ds += 1
                nd = ds + 2
                end = len(qs)
                while hs < end:
                    u = qs[hs]
                    hs += 1
                    v = u - 1
                    dn = dist[v]
                    if dn == 1:
                        dist[v] = nd
                        qsa(v)
                    elif dn < 0:
                        cand = ds - dn - 2
                        if best == 0 or cand < best:
                            best = cand
                    v = u + 1
                    dn = dist[v]
                    if dn == 1:
                        dist[v] = nd
                        qsa(v)
                    elif dn < 0:
                        cand = ds - dn - 2
                        if best == 0 or cand < best:
                            best = cand
                    v = u - w
                    dn = dist[v]
                    if dn == 1:
                        dist[v] = nd
                        qsa(v)
                    elif dn < 0:
                        cand = ds - dn - 2
                        if best == 0 or cand < best:
                            best = cand
                    v = u + w
                    dn = dist[v]
                    if dn == 1:
                        dist[v] = nd
                        qsa(v)
                    elif dn < 0:
                        cand = ds - dn - 2
                        if best == 0 or cand < best:
                            best = cand
                fs = len(qs) - end
                if fs == 0:
                    ans = best if best else -1
                    break
                if best and ds + de >= best:
                    ans = best
                    break
            else:
                pick_s = True
                de += 1
                nd = -(de + 2)
                end = len(qe)
                while he < end:
                    u = qe[he]
                    he += 1
                    v = u - 1
                    dn = dist[v]
                    if dn == 1:
                        dist[v] = nd
                        qea(v)
                    elif dn > 1:
                        cand = de + dn - 2
                        if best == 0 or cand < best:
                            best = cand
                    v = u + 1
                    dn = dist[v]
                    if dn == 1:
                        dist[v] = nd
                        qea(v)
                    elif dn > 1:
                        cand = de + dn - 2
                        if best == 0 or cand < best:
                            best = cand
                    v = u - w
                    dn = dist[v]
                    if dn == 1:
                        dist[v] = nd
                        qea(v)
                    elif dn > 1:
                        cand = de + dn - 2
                        if best == 0 or cand < best:
                            best = cand
                    v = u + w
                    dn = dist[v]
                    if dn == 1:
                        dist[v] = nd
                        qea(v)
                    elif dn > 1:
                        cand = de + dn - 2
                        if best == 0 or cand < best:
                            best = cand
                fe = len(qe) - end
                if fe == 0:
                    ans = best if best else -1
                    break
                if best and ds + de >= best:
                    ans = best
                    break
        out.append(str(ans))
    return ("\n".join(out) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    in_path = None
    out_path = None
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    for name in names:
        if name.endswith(".in"):
            in_path = in_dir + "/" + name
            out_path = out_dir + "/" + name[:-3] + ".out"
            break
    if in_path is None:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))
    else:
        with open(in_path, "rb") as f:
            data = f.read()
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "wb") as f:
            f.write(solve(data))


if __name__ == "__main__":
    main()
