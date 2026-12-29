"""Writes the real sizes of every piece of furniture in the libraries to plans/lib.json, for deckrooms.py. blender -b --factory-startup -P furnlib.py"""
import sys,os,json,importlib,traceback
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); os.chdir(H)
from furn import LIB
for m in('furn_first','furn_steer','furn_service','furn_stores','furn_barber','furn_aft','furn_period1','furn_period2','styles_first'):
    if os.path.exists(f'{m}.py'):
        try: importlib.import_module(m)
        except Exception: print('MODULE',m); traceback.print_exc()
json.dump({n:[round(v['w'],3),round(v['d'],3),round(v['h'],3)] for n,v in sorted(LIB.items())},open('plans/lib.json','w'),indent=0); print('LIB',len(LIB))
