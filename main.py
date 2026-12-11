import gc
import os
import _json
from itertools import compress

gc.disable()


class _JsonCtx:
    object_hook = None
    parse_float = float
    parse_int = int
    parse_constant = None
    strict = False
    object_pairs_hook = None
    parse_object = None
    parse_array = None
    parse_string = None
    memo = {}


def _solve_dense(n, m, us, vs, ws):
    step = max(1, m // 256)
    sample = sorted(ws[::step])
    k = min(len(sample) - 1, max(3, int(len(sample) * (3.0 * n / m))))
    pivot = sample[k]
    light = list(compress(range(m), map(pivot.__ge__, ws)))
    if len(light) >= m * 0.5:
        light = list(range(m))
    light.sort(key=ws.__getitem__)

    parent = [-1] * n
    total = 0
    rem = n - 1
    for i in light:
        u = us[i]
        v = vs[i]
        pu = parent[u]
        pv = parent[v]
        if pu >= 0:
            if pu == pv:
                continue
            while (gp := parent[pu]) >= 0:
                parent[u] = gp
                u = pu
                pu = gp
            u = pu
            pu = gp
        if pv >= 0:
            while (gp := parent[pv]) >= 0:
                parent[v] = gp
                v = pv
                pv = gp
            v = pv
            pv = gp
        if u != v:
            if pu > pv:
                parent[v] = pu + pv
                parent[u] = v
            else:
                parent[u] = pu + pv
                parent[v] = u
            total += ws[i]
            rem -= 1
            if rem == 0:
                return total

    if len(light) == m:
        return -1

    if rem == 1:
        roots = [r for r in range(n) if parent[r] < 0]
        r0, r1 = roots[0], roots[1]
        if parent[r0] == -1 or parent[r1] == -1:
            x = r0 if parent[r0] == -1 else r1
            best = None
            pos = 0
            u_idx = us.index
            try:
                while True:
                    i = u_idx(x, pos)
                    pos = i + 1
                    if vs[i] != x:
                        w = ws[i]
                        if best is None or w < best:
                            best = w
            except ValueError:
                pass
            pos = 0
            v_idx = vs.index
            try:
                while True:
                    i = v_idx(x, pos)
                    pos = i + 1
                    if us[i] != x:
                        w = ws[i]
                        if best is None or w < best:
                            best = w
            except ValueError:
                pass
            return -1 if best is None else total + best

        comp = [0] * n
        for v in range(n):
            r = v
            while parent[r] >= 0:
                r = parent[r]
            comp[v] = r
        best = None
        for i in compress(range(m), map(pivot.__lt__, ws)):
            if comp[us[i]] != comp[vs[i]]:
                w = ws[i]
                if best is None or w < best:
                    best = w
        return -1 if best is None else total + best

    comp = [0] * n
    for v in range(n):
        r = v
        while parent[r] >= 0:
            r = parent[r]
        comp[v] = r
    heavy = [i for i in compress(range(m), map(pivot.__lt__, ws)) if comp[us[i]] != comp[vs[i]]]
    heavy.sort(key=ws.__getitem__)
    for i in heavy:
        u = us[i]
        v = vs[i]
        pu = parent[u]
        pv = parent[v]
        if pu >= 0:
            if pu == pv:
                continue
            while (gp := parent[pu]) >= 0:
                parent[u] = gp
                u = pu
                pu = gp
            u = pu
            pu = gp
        if pv >= 0:
            while (gp := parent[pv]) >= 0:
                parent[v] = gp
                v = pv
                pv = gp
            v = pv
            pv = gp
        if u != v:
            if pu > pv:
                parent[v] = pu + pv
                parent[u] = v
            else:
                parent[u] = pu + pv
                parent[v] = u
            total += ws[i]
            rem -= 1
            if rem == 0:
                return total
    return -1


def solve():
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read()

    out_path = '/output/' + name[:-3] + '.out'
    nl = data.find(10)
    header = data[:nl].split() if nl != -1 else data.split()
    n = int(header[0])
    m = int(header[1])

    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        end = len(data) - 1 if data[-1] == 10 else len(data)
        s = '[' + data[nl + 1 : end].translate(bytes.maketrans(b' \n', b',,')).decode('ascii') + ']'
        arr, _ = _json.make_scanner(_JsonCtx())(s, 0)
        us = arr[0::3]
        vs = arr[1::3]
        ws = arr[2::3]

        if m >= 6 * n:
            ans = _solve_dense(n, m, us, vs, ws)
        elif 5 * n <= 2 * m and len({*us, *vs}) < n:
            ans = -1
        else:
            order = sorted(range(m), key=ws.__getitem__)
            parent = [-1] * n
            total = 0
            rem = n - 1

            for i in order:
                u = us[i]
                v = vs[i]
                pu = parent[u]
                pv = parent[v]
                if pu >= 0:
                    if pu == pv:
                        continue
                    while (gp := parent[pu]) >= 0:
                        parent[u] = gp
                        u = pu
                        pu = gp
                    u = pu
                    pu = gp
                if pv >= 0:
                    while (gp := parent[pv]) >= 0:
                        parent[v] = gp
                        v = pv
                        pv = gp
                    v = pv
                    pv = gp
                if u != v:
                    if pu > pv:
                        parent[v] = pu + pv
                        parent[u] = v
                    else:
                        parent[u] = pu + pv
                        parent[v] = u
                    total += ws[i]
                    rem -= 1
                    if rem == 0:
                        break

            ans = total if rem == 0 else -1

    with open(out_path, 'wb') as f:
        f.write(f'{ans}\n'.encode())
    os._exit(0)


if __name__ == '__main__':
    solve()
