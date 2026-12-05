"""Minimal read-only Yjs v1 update decoder: merges updates, integrates sequence items (YATA), returns root-key -> text."""
import json, struct


class Dec:
    def __init__(s, b): s.b, s.p = b, 0
    def u8(s):
        v = s.b[s.p]; s.p += 1; return v
    def vu(s):
        r, sh = 0, 0
        while True:
            c = s.b[s.p]; s.p += 1
            r |= (c & 0x7f) << sh; sh += 7
            if c < 0x80: return r
    def vi(s):
        c = s.b[s.p]; s.p += 1
        r = c & 0x3f; neg = c & 0x40; sh = 6
        while c & 0x80:
            c = s.b[s.p]; s.p += 1; r |= (c & 0x7f) << sh; sh += 7
        return -r if neg else r
    def buf(s):
        n = s.vu(); v = s.b[s.p:s.p + n]; s.p += n; return v
    def vs(s):
        return s.buf().decode('utf-8', errors='replace')
    def any(s):
        t = s.u8()
        if t == 127 or t == 126: return None
        if t == 125: return s.vi()
        if t == 124: v = struct.unpack('>f', s.b[s.p:s.p+4])[0]; s.p += 4; return v
        if t == 123: v = struct.unpack('>d', s.b[s.p:s.p+8])[0]; s.p += 8; return v
        if t == 122: v = struct.unpack('>q', s.b[s.p:s.p+8])[0]; s.p += 8; return v
        if t == 121: return False
        if t == 120: return True
        if t == 119: return s.vs()
        if t == 118:
            n = s.vu(); return {s.vs(): s.any() for _ in range(n)}
        if t == 117:
            n = s.vu(); return [s.any() for _ in range(n)]
        if t == 116: return bytes(s.buf())
        return None


def units(text):
    out = []
    for ch in text:
        if ord(ch) > 0xffff:
            out += [ch, '']
        else:
            out.append(ch)
    return out


def decode(b, items, dels):
    d = Dec(b)
    nc = d.vu()
    for _ in range(nc):
        ns = d.vu(); client = d.vu(); clock = d.vu()
        for _ in range(ns):
            info = d.u8(); kind = info & 0x1f
            if kind == 0:  # GC
                n = d.vu(); dels.append((client, clock, n)); clock += n; continue
            if kind == 10:  # skip
                clock += d.vu(); continue
            origin = (d.vu(), d.vu()) if info & 0x80 else None
            rorigin = (d.vu(), d.vu()) if info & 0x40 else None
            parent = psub = None
            if not (info & 0xC0):
                if d.vu() == 1:
                    parent = ('root', d.vs())
                else:
                    parent = ('id', (d.vu(), d.vu()))
                if info & 0x20:
                    psub = d.vs()
            cont = []  # list of unit values
            deleted = False
            if kind == 1:
                n = d.vu(); cont = [None] * n; deleted = True
            elif kind == 2:
                n = d.vu(); cont = [('json', d.vs()) for _ in range(n)]
            elif kind == 3:
                cont = [('bin', d.buf())]
            elif kind == 4:
                cont = units(d.vs())
            elif kind == 5:
                cont = [('embed', d.vs())]
            elif kind == 6:
                cont = [('format', d.vs(), d.vs())]
            elif kind == 7:
                tr = d.vu()
                key = d.vs() if tr in (3, 5) else None
                cont = [('type', tr, key)]
            elif kind == 8:
                n = d.vu(); cont = [('any', d.any()) for _ in range(n)]
            elif kind == 9:
                g = d.vs(); o = d.any(); cont = [('doc', g)]
            else:
                raise ValueError(f'unknown content {kind}')
            for i, v in enumerate(cont):
                iid = (client, clock + i)
                if iid in items:
                    continue
                items[iid] = dict(id=iid, origin=origin if i == 0 else (client, clock + i - 1), rorigin=rorigin,
                                  parent=parent if i == 0 else None, psub=psub, v=v, deleted=deleted, first=(i == 0), head=(client, clock))
            clock += len(cont)
    # delete set
    try:
        n = d.vu()
        for _ in range(n):
            client = d.vu(); k = d.vu()
            for _ in range(k):
                c0 = d.vu(); ln = d.vu(); dels.append((client, c0, ln))
    except IndexError:
        pass


def texts(blobs):
    items, dels = {}, []
    for b in blobs:
        if b:
            try:
                decode(bytes(b), items, dels)
            except Exception as e:
                pass
    for c, c0, ln in dels:
        for k in range(c0, c0 + ln):
            if (c, k) in items:
                items[(c, k)]['deleted'] = True
    # resolve parents: inherit from head unit, origin or rorigin
    def par(it, depth=0):
        if it.get('_p') is not None: return it['_p']
        p = it['parent']
        if p is None and not it['first']:
            h = items.get(it['head']); p = par(h, depth + 1) if h and h is not it else None
            it['psub'] = h['psub'] if h else None
        if p is None and depth < 5000:
            for o in (it['origin'], it['rorigin']):
                if o and o in items and o != it['id']:
                    p = par(items[o], depth + 1); it['psub'] = items[o]['psub']
                    if p is not None: break
        it['_p'] = p or ('?', None)
        return it['_p']
    import sys
    sys.setrecursionlimit(100000)
    for it in items.values():
        par(it)
    # sequences: integrate per parent (only psub None)
    seqs = {}
    for it in items.values():
        if it['psub'] is None:
            seqs.setdefault(it['_p'], []).append(it)
    out = {}
    for p, lst in seqs.items():
        # linked list via dict
        right = {}; left = {}; start = [None]
        done = set()
        pending = sorted(lst, key=lambda x: (x['id'][1], x['id'][0]))
        idx = {x['id'] for x in lst}
        progress = True
        while pending and progress:
            progress = False; rest = []
            for it in pending:
                o, r = it['origin'], it['rorigin']
                if (o and o in idx and o not in done) or (r and r in idx and r not in done):
                    rest.append(it); continue
                # integrate
                L = o if (o in done) else None
                R = r if (r in done) else None
                cur = right.get(L) if L else start[0]
                conflicting, before = set(), set()
                while cur is not None and cur != R:
                    before.add(cur); conflicting.add(cur)
                    ci = items[cur]
                    if ci['origin'] == it['origin']:
                        if ci['id'][0] < it['id'][0]:
                            L = cur; conflicting.clear()
                        elif ci['rorigin'] == it['rorigin']:
                            break
                    elif ci['origin'] is not None and ci['origin'] in before:
                        if ci['origin'] not in conflicting:
                            L = cur; conflicting.clear()
                    else:
                        break
                    cur = right.get(cur)
                me = it['id']
                nxt = right.get(L) if L else start[0]
                if L:
                    right[L] = me
                else:
                    start[0] = me
                left[me] = L; right[me] = nxt
                if nxt: left[nxt] = me
                done.add(me); progress = True
            pending = rest
        s = []
        cur = start[0]; guard = 0
        while cur is not None and guard < 10_000_000:
            it = items[cur]; guard += 1
            if not it['deleted']:
                v = it['v']
                if isinstance(v, str):
                    s.append(v)
                elif isinstance(v, tuple) and v[0] == 'embed':
                    try:
                        e = json.loads(v[1]); s.append('@' + str(e.get('name') or e.get('title') or e.get('text') or ''))
                    except Exception:
                        pass
            cur = right.get(cur)
        key = p[1] if p[0] == 'root' else f'id:{p[1]}'
        out[key] = ''.join(s)
    return out
