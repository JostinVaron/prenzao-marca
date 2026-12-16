import time, pickle, sys
from concurrent.futures import ProcessPoolExecutor
import lc, prev, blocks
def mk(ch):
    p = lc.L[ch]().build(); x0, y0, x1, y1 = p.bounds
    return ch, blocks.to_rec(p), x1 - x0 + 66, 33 - x0
if __name__ == '__main__':
    t = time.time(); names = sys.argv[1].split(',') if len(sys.argv) > 1 else sorted(lc.L)
    with ProcessPoolExecutor(2) as ex: R = list(ex.map(mk, names))
    try: old = pickle.load(open('/tmp/lc.pkl', 'rb'))
    except Exception: old = {}
    for ch, v, adv, lsb in R: old[ch] = (v, adv, lsb)
    pickle.dump(old, open('/tmp/lc.pkl', 'wb'))
    G = prev.caps()
    for ch, (v, adv, lsb) in old.items(): G[ch] = (blocks.from_rec(v), adv, lsb)
    prev.render(G, ['abcdefghijklm', 'nopqrstuvwxyz', 'Hamburguesa doble', 'PRENZAO sandwich'], 0.16)
    print(round(time.time() - t, 1), 's')
