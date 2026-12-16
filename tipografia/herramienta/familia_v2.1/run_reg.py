import time, pickle, sys
from concurrent.futures import ProcessPoolExecutor
import reg, prev, blocks
def mk(n):
    p = reg.ALL[n]().build(); x0, y0, x1, y1 = p.bounds
    return n, blocks.to_rec(p), x1 - x0, x0
if __name__ == '__main__':
    t = time.time(); names = sys.argv[1].split(',') if len(sys.argv) > 1 and sys.argv[1] else sorted(reg.ALL)
    with ProcessPoolExecutor(2) as ex: R = list(ex.map(mk, names))
    try: old = pickle.load(open('/tmp/reg.pkl', 'rb'))
    except Exception: old = {}
    for n, v, w, x0 in R: old[n] = (v, w, x0)
    pickle.dump(old, open('/tmp/reg.pkl', 'wb'))
    N = {'zero': '0', 'one': '1', 'two': '2', 'three': '3', 'four': '4', 'five': '5', 'six': '6', 'seven': '7', 'eight': '8', 'nine': '9'}
    G = {}
    for n, (v, w, x0) in old.items(): G[N.get(n, n)] = (blocks.from_rec(v), w + 2 * 45, 45 - x0)
    prev.render(G, ['ABCDEFGHIJKLM', 'NOPQRSTUVWXYZ', 'abcdefghijklm', 'nopqrstuvwxyz', '0123456789', 'Hamburguesa doble', 'PRENZAO Sandwich'], 0.12, '/tmp/reg.png')
    print(round(time.time() - t), 's')
