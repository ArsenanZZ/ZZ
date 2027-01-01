"""Redraw the map half of finished poster-maps in place, after a medal drawing changed.

Usage: refresh_plain_medal_maps.py [state ...]     Omaha and Maine also get their poster swapped with swap_poster.py.
"""
import sys
from concurrent.futures import ThreadPoolExecutor
import build_medal_maps as m
import build_old_run50_maps # registers the run50-medals/* states
from fill_alaska_gap import fill
ALIAS={'indianapolis':('run50-medals/in','indianapolis-plain-20261230'),'atlanta':('run50-medals/ga','atlanta-plain-20261230')}
PLAIN='delaware minnesota connecticut rhode-island massachusetts maine omaha baltimore atlantic-city mississippi indianapolis atlanta'.split()
def one(s):
    k=s
    if s in ALIAS:k,a=ALIAS[s];m.STATES[k]=(a,)+tuple(m.STATES[k][1:])
    r=m.main(k);return s,r[1],r[2],r[3],fill(str(m.ROOT/'assets'/m.STATES[k][0]/'poster-map.jpg'))
if __name__=='__main__':
    with ThreadPoolExecutor(4) as e:
        for r in e.map(one,sys.argv[1:] or PLAIN):print(*r,flush=True)
