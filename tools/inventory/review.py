"""Rebuild the field notes. Coordinates on plan.json use delta tenths of a foot."""
from pathlib import Path
from html import escape
import base64,json
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
here=Path(__file__).resolve().parent
web=here.parents[1]/'web'
public=web/'public'
def read(p):return json.loads(p.read_text())
notes=read(web/'src/plan-review.json')
plan=read(public/'plan.json')
def ring(data):
    x=y=0
    for dy,dx in zip(data[::2],data[1::2]):
        x+=dx;y+=dy
        yield x/10,y/10
rooms={d['id']+':'+str(o['i']):Polygon(list(ring(o['p'])),[list(ring(h)) for h in o.get('h',[])]).buffer(0)
       for d in plan['decks'] if d['id'] in ('E','F') for o in d['rooms']}
def shape(key):
    section,i=key.split('/')
    r=next(r for r in read(public/section/'room.json')['rooms'] if r['r']==int(i))
    return Polygon(r['p'],r.get('holes',[])).buffer(0)
def links(key):
    plate='https://archive.org/details/the_shipbuilder_special_numbers_images_201909/page/n'
    a={'IV':('Plate IV · E Deck',plate+'318/mode/1up'),'V':('Plate V · F Deck',plate+'320/mode/1up'),
       'inquiry':('1912 inquiry','https://titanicinquiry.org/BOTInq/BOTReport/botRepAccomo.php'),
       'office':('Working arrangements','https://www.encyclopedia-titanica.org/working-arrangements-of-the-ships.html'),
       'e':('Beveridge · E Deck','https://www.encyclopedia-titanica.org/titanic-deckplans/e-deck.html'),
       'key':('Locker key','https://www.encyclopedia-titanica.org/deck-plan-key.html'),
       'bath':('Bath photograph','https://commons.wikimedia.org/wiki/File:Scheepvaart,_scheepsrampen,_SFA022806878.jpg'),
       'wt':('Watertight doors','https://titanicinquiry.org/BOTInq/BOTReport/botRepTitanic.php')}
    groups={'E:376':'IV V inquiry','E:379':'IV V e','E:380':'IV e office','E:393':'IV e key',
            'F:321':'V IV inquiry','F:1006':'V inquiry wt bath'}
    return ''.join(f'<a href="{a[k][1]}" target="_blank" rel="noopener">{a[k][0]} ↗</a>' for k in groups.get(key,'IV inquiry').split())
def drawing(key,row):
    target=rooms[key]
    segments=[shape(k) for k in row['sections']] if len(row['sections'])>1 else []
    x,y=row['pose'][:2]
    x0,y0,x1,y1=target.bounds
    if segments:
        bounds=box(x0-2,y0-4,x1+2,y1+4)
    else:
        mid=(min(y,y0)+max(y,y1))/2
        mx=(min(x,x0)+max(x,x1))/2
        bounds=box(mx-11,mid-21,mx+11,mid+21)
    x0,y0,x1,y1=bounds.bounds
    scale=min(556/(y1-y0),184/(x1-x0))
    def xy(x,y):return (290+(y-(y0+y1)/2)*scale,105+(x-(x0+x1)/2)*scale)
    def draw(g,ink):
        if g.is_empty:return ''
        if hasattr(g,'geoms'):return ''.join(draw(v,ink) for v in g.geoms)
        if g.geom_type!='Polygon':return ''
        d=' '.join('M'+' '.join('%.2f,%.2f'%xy(u,v) for u,v in ring.coords)+'Z' for ring in [g.exterior,*g.interiors])
        return f'<path class="{ink}" d="{d}"/>'
    pieces=[draw(g.intersection(bounds),'context') for k,g in rooms.items() if k[0]==key[0] and g.intersects(bounds)]
    for j,segment in enumerate(segments):pieces.append(draw(segment,'zone'+str(j%2)))
    pieces.append(draw(target,'subject' if segments else 'outline'))
    cx,cy=xy(x,y)
    line=5 if not segments else 20
    graphic=f'''<svg viewBox="0 0 580 230" role="img" aria-label="Deck plan with bow to the right. Gold marks the traced area and a dot marks the camera.">
      {''.join(pieces)}
      <circle cx="{cx}" cy="{cy}" r="5.3" fill="#122e3c" stroke="white" stroke-width="2"/>
      <path stroke="#173b40" stroke-width="2" d="M14 211v6h{line*scale:.1f}v-6"/>
      <text x="{20+line*scale:.1f}" y="222">{line} ft</text><text x="495" y="222">Bow →</text></svg>'''
    if segments:
        match=target.intersection(unary_union(segments)).area/target.area
        assert match>.90
        detail=f'{len(segments)} parts cover {100*match:.1f}% of the traced area.'
    else:
        detail='Gold marks the original trace. The dot marks the visit.'
    return graphic+'<figcaption>'+detail+'</figcaption>'
blocks=[];nav=[]
for key in ['E:393','E:380','E:379','E:376','F:321','E:1000','E:1001','E:1002','F:1006']:
    row=notes[key];tag=key.replace(':','')
    shot=base64.b64encode((here/'plates'/(tag+'.jpg')).read_bytes()).decode()
    scene=row['sections'][0].split('/')[0]+'/p'+key[2:]
    heading=escape(row['name'])
    nav.append(f'<a href="#{tag}">{tag}</a>')
    other=''
    if len(row['sections'])>1:
        other='<details><summary>Walk each section</summary><div class="sources">'+''.join(f'<a data-visit="{q}">{q.removeprefix("deck").replace("/", " · ")} →</a>' for q in sorted(row['sections']))+'</div></details>'
    blocks.append(f'''<article id="{tag}">
      <div class="view"><a data-visit="{scene}"><img alt="{heading} in the game" src="data:image/jpeg;base64,{shot}" width="1080" height="648"></a>
      <div class="caption"><span>In-game view</span><a class="go" data-visit="{scene}">Walk here →</a></div></div>
      <div class="notes"><small>{key[0]} Deck &nbsp; / &nbsp; Trace {key[2:]} &nbsp; · &nbsp; {row['status']}</small><h2>{heading}</h2>
      <p>{escape(row['evidence'])}</p><p class="limit">{escape(row['confidence'])}</p>
      <figure>{drawing(key,row)}</figure><div class="sources">{links(key)}</div>{other}</div></article>''')
page=(here/'review.html').read_text().replace('[[INDEX]]',''.join(nav)).replace('[[VIEWS]]',''.join(blocks))
(public/'directory/review.html').write_text(page)
print('Nine reconstructed views and nine measured plans')
