"""plans/build/decks.json -> web_next/public/decks.json, with only the sections that are lit and packed"""
import json,os
D=json.load(open('plans/build/decks.json')); P='../web_next/public/'; O={k:[s for s in v if os.path.exists(f"{P}{s['id']}/room.glb") and os.path.exists(f"{P}{s['id']}/lm.jpg")] for k,v in D.items()}; O={k:v for k,v in O.items() if v}
json.dump(O,open(P+'decks.json','w'),separators=(',',':')); print({k:[s['id'] for s in v] for k,v in O.items()})
