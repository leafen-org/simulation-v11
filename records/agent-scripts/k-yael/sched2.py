import csv, json, datetime as dt
D = dt.date; HOL = {D(2026,12,25), D(2026,12,26), D(2027,1,1)}
def wd(d):
    while d.weekday() >= 5 or d in HOL: d += dt.timedelta(1)
    return d
def run(start, n):
    d = wd(start); out = []
    while len(out) < n:
        if d.weekday() < 5 and d not in HOL: out.append(d)
        d += dt.timedelta(1)
    return out[0], out[-1]
nx = lambda d: wd(d + dt.timedelta(1))
HORIZON = D(2027,1,31)
rows = {r['job']: r for r in csv.DictReader(open('$SIM_ROOT/private/k-yael/schedule-draft.csv'))}
slots = []
def fix(j, c, s, e, why): slots.append((j, c, s, e, why))
# fixed blocks, draft 2
fix('KB-J01','B+C',D(2026,12,14),D(2026,12,18),'berth repair: clear debris (C), pontoon + guide pile (B+C), temporary gangway in by Fri 18 Dec; standby Sat-Sun 19-20')
fix('KB-J02','A',D(2026,12,14),D(2027,1,15),'cold store floor raise (option b; board chooses Wed)')
fix('KB-J02b','E',D(2027,1,18),D(2027,1,29),'cold store cold rooms + power after the raise')
fix('KB-J03','D',D(2026,12,14),D(2026,12,15),'Hotel Kaap windows + sign before the market')
fix('MKT-D','D',D(2026,12,16),D(2026,12,18),'market round, sign/glazing: J34, J31, J33, J32, J36 (two pairs)')
fix('MKT-F','F',D(2026,12,14),D(2026,12,17),'market round, interior clean-up: J27, J28, J17, J21, J20, J25')
fix('KB-J14','E',D(2026,12,14),D(2026,12,16),'fish shop cold counter before the market')
fix('MKT-E','E',D(2026,12,17),D(2026,12,18),'market round, power safety checks in the flooded shops (two pairs)')
free = {'A': nx(D(2027,1,15)), 'B': D(2026,12,21), 'C': D(2026,12,21), 'D': D(2026,12,21), 'E': D(2026,12,21), 'F': D(2026,12,18)}
busy = {'E': [(D(2027,1,18), D(2027,1,29))]}
# gangway: B fabricates the new gangway in January, then swap B+C (stop window to agree)
plan = {
 'KB-J03R':('D',13,'Hotel Kaap facade and glazing (rest)'),
 'KB-J05':('A',10,'auction hall floor and doors'), 'KB-J06':('F',6,'interior refit'),
 'KB-J07':('D',5,'roof; ground floor F later'), 'KB-J08':('E',10,'electrical Quay 3'),
 'KB-J09':('F',5,'interior refit'), 'KB-J11':('F',5,'interior refit'),
 'KB-J12':('D',4,'roof; shop floor F later'), 'KB-J13':('D',5,'roof; ground floor F later'),
 'KB-J15':('B',15,'jetty Quay 3 (steel)'), 'KB-J16':('C',10,'quay cranes'),
 'KB-J18':('F',5,'floor and kitchen'), 'KB-J19':('D',3,'sign, window; floor later'),
 'KB-J22':('D',5,'roof; floor later'), 'KB-J23':('C',5,'fuel canopy steel'), 'KB-J24':('F',3,'interior'),
 'KB-J26':('D',4,'shed roof'), 'KB-J29':('F',3,'interior'), 'KB-J30':('F',5,'office'),
 'KB-J35':('F',3,'fence and gate'), 'KB-J37':('F',5,'net and gear store'), 'KB-J38':('F',3,'floor'),
 'KB-J39':('D',5,'roof'), 'KB-J40':('D',4,'facade'),
 # full repairs of the market-round shops stay in the order
 'KB-J17':('F',3,'floor and counter (after clean-up)'), 'KB-J20':('F',3,'floor and shelving (after clean-up)'),
 'KB-J21':('F',4,'floor and oven room (after clean-up)'), 'KB-J25':('F',3,'floor and shelving (after clean-up)'),
 'KB-J27':('A',3,'workshop floor'), 'KB-J28':('A',3,'machine plinth'),
 'KB-J31':('D',3,'roof (after glazing)'), 'KB-J33':('D',3,'roof (after glazing)'), 'KB-J34':('D',2,'roof (after sign)'),
 'KB-J32':('D',1,'glazing finish'), 'KB-J36':('F',2,'stall frame'),
}
# gangway fabrication + swap fixed for B: fabricate 4-15 Jan, swap Mon-Tue 18-19 Jan (stop window to agree)
fix('KB-J01-new','B',D(2027,1,4),D(2027,1,15),'new gangway made in our yard (steel ordered after advance)')
fix('KB-J01-swap','B+C',D(2027,1,18),D(2027,1,19),'swap temporary -> new gangway, stop window to agree with Veerdienst')
busy['B'] = [(D(2027,1,4),D(2027,1,19))]; busy['C'] = [(D(2027,1,18),D(2027,1,19))]
order = ['KB-J03R'] + sorted([j for j in plan if j != 'KB-J03R'], key=lambda j: rows[j]['requested_on'])
waiting = []
for j in order:
    c, n, why = plan[j]
    st = free[c]
    while True:
        s, e = run(st, n)
        clash = [b for b in busy.get(c, []) if not (e < b[0] or s > b[1])]
        if not clash: break
        st = nx(clash[0][1])
    if e > HORIZON: waiting.append((j, c, n, why)); continue
    slots.append((j, c, s, e, why)); free[c] = nx(e)
by = {}
for j,c,s,e,w in slots:
    for x in c.split('+'): by.setdefault(x, []).append((s,e,j))
ok = True
for x, L in by.items():
    L.sort()
    for a,b in zip(L, L[1:]):
        if b[0] <= a[1]: ok = False; print('OVERLAP', x, a, b)
print('no overlap' if ok else 'OVERLAPS!')
for x in 'ABCDEF':
    L = sorted(by.get(x, [])); print(x, len(L), 'blocks; last ends', L[-1][1])
print('waiting:', [w[0] for w in waiting])
json.dump({'slots':[(j,c,s.isoformat(),e.isoformat(),w) for j,c,s,e,w in slots],'waiting':waiting}, open('tmp/sched2.json','w'))
