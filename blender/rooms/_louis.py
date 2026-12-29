# carved ornament shared by the Louis XV rooms: taken from the B-64 file so both rooms use the same hand
_s=open('rooms/b64.py').read(); exec(_s[_s.index('def scroll('):_s.index('def cornice(')])
_a=_s.index('def extr('); exec(_s[_a:_s.index('def bed(')])
