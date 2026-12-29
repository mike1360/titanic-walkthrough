"""Keeps the page's list of lamp fittings in step with the lit staircase."""
import json
f='../web_next/public/ship/nav.json'; d=json.load(open(f)); d['lamps']=[[round(v,3) for v in(p[0],p[1],p[2]+1.15)] for p in json.load(open('raw/lamps.json'))]; json.dump(d,open(f,'w'),separators=(',',':'))
