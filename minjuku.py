import lifelib, os, heapq
from pathlib import Path
curr_folder = os.path.dirname(__file__)
comp_files = list(Path(curr_folder).rglob("*.sjk"))
sess = lifelib.load_rules("b3s23")
lt = sess.lifetree(n_layers=1)
oriens = ("identity", "rot90", "rot180", "rot270", "flip_y", "swap_xy_flip", "flip_x", "swap_xy")
orien_letters = "FLBRflbr"
inv_ocodes = dict(zip(orien_letters, oriens))
moore = lt.pattern("3o$3o$3o")(-1, -1)
known=set()
inp="2026-12-25-h14m18utc2.txt"
with open(inp) as n:
    pats=[i.strip() for i in n.readlines()]
class gset:
    def __init__(self, ll):
        self.l = ll
    @property
    def s(self):
        return self.l[0] + self.l[1] + self.l[2] + self.l[3]
    def __getitem__(self, n):
        return gset([part[n] for part in self.l])
    def __call__(self, *args):
        temp = self.l
        if len(args) & 1:
            o = args[0]
            r0, r1, r2, r3 = [part(o) for part in temp]
            if o == "identity": temp = [r0, r1, r2, r3]
            elif o == "rot90": temp = [r1, r2, r3, r0]
            elif o == "rot180": temp = [r2, r3, r0, r1]
            elif o == "rot270": temp = [r3, r0, r1, r2]
            elif o == "flip_y": temp = [r3, r2, r1, r0]
            elif o == "swap_xy_flip": temp = [r2, r1, r0, r3]
            elif o == "flip_x": temp = [r1, r0, r3, r2]
            elif o == "swap_xy": temp = [r0, r3, r2, r1]
        if len(args) >= 2:
            temp = [part(args[-2], args[-1]) for part in temp]
        return gset(temp)
    def pairs(self):
        res = []
        for salvo in [self.l[0], self.l[1]("rot90"), self.l[2]("rot180"), self.l[3]("rot270")]:
            codes = []
            for phase in range(4):
                for (x, y) in salvo.match(gliders[phase]).coords():
                    time = 1 - 4 * (x + 1) - (phase + 1) % 4
                    lane = x - y + (0 < phase < 3)
                    codes.append((time, lane))
            codes.sort()
            res.append(codes)
        return res
    def reconstruct(gstr):
        fields, _, trans_str = gstr.partition("@")
        res = []
        if not trans_str:
            t, o, shift_x, shift_y = 0, "identity", 0, 0
        else:
            for c in "FLBRflbr":
                m = trans_str.partition(c)
                if m[1]:
                    t, o = int(m[0]), inv_ocodes[m[1]]
                    shift_x, shift_y = [int(x) for x in m[2].split()]
        for field in fields.split("/"):
            salvo = lt.pattern()
            for (time, lane) in zip(*[iter(field.split())] * 2):
                time, lane = int(time), int(lane)
                salvo += lt.pattern("bo$2bo$3o")(0, -lane)[-time - t - 4]
            if   len(res) == 1: salvo = salvo("rot270")
            elif len(res) == 2: salvo = salvo("rot180")
            elif len(res) == 3: salvo = salvo("rot90")
            res.append(salvo)
        return gset(res)(o, shift_x, shift_y)
def decode_comp(comp_str):
    in_data, glider_data, out_data = comp_str.split(">")
    if out_data == "xs0_0": out_data = ""
    apgcode = in_data.partition("+")[0]
    fields = glider_data.partition("@")[0]
    n_gliders = sum(len(part.split()) // 2 for part in fields.split("/"))
    return (apgcode, n_gliders, out_data)
def realise_comp(comp_str, separate=False, advance=-2):
    in_data, glider_data, out_data = comp_str.split(">")
    apgcode, _, phase = in_data.partition("+")
    phase = int(phase) if phase else 0
    base = lt.pattern(apgcode)[phase]
    glider_set = gset.reconstruct(glider_data)
    if separate:
        return (base, glider_set)
    return base[advance] + glider_set[advance].s
def read_components(flist=comp_files, verbose=False):
    res = set()
    for fn in flist:
        if verbose: print(f"Reading {fn}")
        try:
            with open(fn, 'r') as f:
                for line in f:
                    line = line.partition("#")[0].rstrip()
                    if line: res.add(line)
        except FileNotFoundError:
            continue
    return res 
def disjoint_ranges_check(pos_gliders, constell, neg_gliders, direc, d, p):
    if 4 * abs(d) < p: order = [pos_gliders, constell, neg_gliders]
    elif 4 * d < -p: order = [pos_gliders, neg_gliders, constell]
    elif 4 * d > p: order = [constell, pos_gliders, neg_gliders]
    elif 4 * d == -p: order = [pos_gliders, constell + neg_gliders]
    elif 4 * d == p: order = [constell + pos_gliders, neg_gliders]
    ranges = []
    for pat in order:
        if not pat: continue
        x, y, width, height = pat.convolve(moore).getrect()
        if direc == "x": ranges += [x, x + width - 1]
        elif direc == "y": ranges += [y, y + height - 1]
    return all(ranges[i] < ranges[i + 1] for i in range(len(ranges) - 1))
def rewind_check(base, glider_set):
    x, y = base.displacement
    p = base.period
    for expo in range(64):
        base_rw = base[-2 ** expo]
        glider_set_rw = glider_set[-2 ** expo]
        if (base_rw + glider_set_rw.s)[2 ** expo] != base + glider_set.s:
            return False
        se, sw, nw, ne = glider_set_rw.l
        c1 = disjoint_ranges_check(se + ne, base_rw, sw + nw, "x", x, p)
        c2 = disjoint_ranges_check(se + sw, base_rw, ne + nw, "y", y, p)
        if c1 and c2:
            return True
    return True
def check_single_line(line):
    base, glider_set = realise_comp(line, separate=True)
    if not rewind_check(base, glider_set):
        raise ValueError(f"{line} is not infinitely rewindable")
    pat = base[-2] + glider_set[-2].s
    out_params = pat.oscar(verbose=False, return_apgcode=True, maxexp=20)
    if not out_params:
        raise ValueError(f"input gliders of {line} do not produce a periodic object")
    out_apgcode = out_params["apgcode"]
    expected = line.split(">")[2]
    if not expected: expected = "xs0_0"
    if expected != out_apgcode:
        raise ValueError(f"{line} does not produce expected output: {expected} != {out_apgcode}")
    return True
def dijkstra(mode, seed="", prefer_long=False):
    db = {}
    for line in read_components(mode):
        in_str, n, out_str = decode_comp(line)
        if in_str not in db: db[in_str] = []
        db[in_str].append((n, out_str, line))
    res = {seed: [0, None, None]}
    pq = [(0, seed)]
    while pq:
        dist, curr = heapq.heappop(pq)
        if dist > res[curr][0]: continue
        for neighbour in db.get(curr, []):
            ndist = dist + neighbour[0] - (1e-6 if prefer_long else 0)
            if neighbour[1] not in res or ndist < res[neighbour[1]][0] or \
            ndist == res[neighbour[1]][0] and neighbour[2] < res[neighbour[1]][2]:
                heapq.heappush(pq, (ndist, neighbour[1]))
                res[neighbour[1]] = [ndist, curr, neighbour[2]]
    if prefer_long:
        for k in res: res[k][0] = round(res[k][0])
    return res
def lookup_synth(min_paths, cstr_or_name, orien_lock=True, gnf=False, verbose=False):
    if cstr_or_name in min_paths:
        cstr = cstr_or_name
    else:
        raise ValueError
    N = min_paths[cstr][0]
    curr, lines = cstr, []
    while curr != "":
        pred = min_paths[curr]
        lines.append(pred[2])
        curr = pred[1]
    if verbose:
        for line in lines[::-1]:
            if not line in known:
                known.add(line)
                print(line+("\n" if not (cstr==pats[-1] and line!=lines[-1]) else ""),end="")
    return N
def l(out, inp):
    min_paths = dijkstra(["componentlines.sjk"])
    unsolved=[]
    for pat in pats:
        try:
            N = lookup_synth(min_paths, pat, verbose="True")
        except ValueError:
            unsolved.append(pat)
    with open(out,"w") as g:
        for n in range(len(unsolved)):
            g.write(unsolved[n]+("\n" if n!=len(unsolved)-1 else ""))
def checkfile(f):
    with open(f,"r") as check:
        sjk=check.readlines()
    print("Beginning check")
    for i in range(len(sjk)):
        check_single_line(sjk[i].strip())
        if i%10000==0 and i!=0:print(f"{i}/{str(len(sjk))}")
    print("Check finished")
l("proof.txt",inp)