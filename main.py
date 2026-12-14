import os

def bbmc(n, adj, best):
    """Maximum clique in the complement graph (= maximum independent set),
    bitmask branch and bound with greedy colouring bound (Tomita-style)."""
    full = (1 << n) - 1
    cadj = [full & ~adj[v] & ~(1 << v) for v in range(n)]
    best = [best]
    def expand(r, P):
        verts = []
        cols = []
        vappend = verts.append
        cappend = cols.append
        color = 0
        p = P
        while p:
            color += 1
            avail = p
            while avail:
                lsb = avail & -avail
                v = lsb.bit_length() - 1
                vappend(v)
                cappend(color)
                p &= ~lsb
                avail &= ~lsb
                avail &= ~cadj[v]
        for i in range(len(verts) - 1, -1, -1):
            if r + cols[i] <= best[0]:
                return
            v = verts[i]
            newP = P & cadj[v]
            if newP:
                expand(r + 1, newP)
            elif r + 1 > best[0]:
                best[0] = r + 1
            P &= ~(1 << v)
    expand(0, full)
    return n - best[0]

def greedy_alpha(n, adj):
    """Min-degree greedy independent set: a lower bound on alpha."""
    mask = (1 << n) - 1
    cnt = 0
    while mask:
        mm = mask
        bv = 0
        bd = 99
        while mm:
            lsb = mm & -mm
            v = lsb.bit_length() - 1
            mm ^= lsb
            d = (adj[v] & mask).bit_count()
            if d < bd:
                bd = d
                bv = v
        cnt += 1
        mask &= ~((1 << bv) | adj[bv])
    return cnt

def renumber_asc(n, adj):
    """Relabel vertices by ascending degree: low-degree vertices are
    coloured first, which tightens the bound on sparse graphs."""
    order = sorted(range(n), key=lambda v: adj[v].bit_count())
    pos = [0] * n
    for i, v in enumerate(order):
        pos[v] = i
    out = [0] * n
    for v in range(n):
        m = 0
        mm = adj[v]
        while mm:
            lsb = mm & -mm
            m |= 1 << pos[lsb.bit_length() - 1]
            mm ^= lsb
        out[pos[v]] = m
    return out

def bipartite_cover(n, adj):
    """Minimum vertex cover via Koenig's theorem if bipartite, else None."""
    adjl = [[u for u in range(n) if adj[v] >> u & 1] for v in range(n)]
    color = [-1] * n
    for s in range(n):
        if color[s] >= 0:
            continue
        color[s] = 0
        stack = [s]
        while stack:
            v = stack.pop()
            for u in adjl[v]:
                if color[u] < 0:
                    color[u] = color[v] ^ 1
                    stack.append(u)
                elif color[u] == color[v]:
                    return None
    match_r = [-1] * n
    def kuhn(v, seen):
        for u in adjl[v]:
            if seen[u]:
                continue
            seen[u] = True
            if match_r[u] < 0 or kuhn(match_r[u], seen):
                match_r[u] = v
                return True
        return False
    matching = 0
    for v in range(n):
        if color[v] == 0 and kuhn(v, [False] * n):
            matching += 1
    return matching

def solve(n, adj):
    if n == 0:
        return 0
    degs = [a.bit_count() for a in adj]
    m = sum(degs) // 2
    if m == 0:
        return 0
    if m <= 2 * n:
        r = bipartite_cover(n, adj)
        if r is not None:
            return r
    if m <= 7 * n and min(degs) != max(degs):
        adj = renumber_asc(n, adj)
    return bbmc(n, adj, greedy_alpha(n, adj))

def main():
    indir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    outdir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(indir)[0]
    data = open(indir + '/' + name, 'rb').read()
    it = iter(map(int, data.split()))
    t = next(it)
    out = []
    for _ in range(t):
        n = next(it)
        m = next(it)
        adj = [0] * n
        for _ in range(m):
            u = next(it)
            v = next(it)
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        out.append(str(solve(n, adj)))
    with open(outdir + '/' + name[:-2] + 'out', 'w') as f:
        f.write('\n'.join(out) + '\n')

main()
