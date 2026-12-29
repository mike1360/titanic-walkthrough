#!/bin/zsh
# Walking tests without a browser. Run this first, and again after every change in web_next/src: it takes fresh copies of the page's own walking code, without the browser parts.
cd "$(dirname "$0")" || exit 1; S=../../../web_next/src
[ -e node_modules ] || ln -s ../../../web_next/node_modules node_modules
sed -e "s#import { FT } from './world.js'#const FT = .3048#" $S/body.js > body.mjs
sed -e "s#from './body.js'#from './body.mjs'#" -e "s#from './nav.js'#from './nav.mjs'#" $S/navmake.js > navmake.mjs
{ echo 'const water=()=>null,FLOAT=0,SW=0,inPool=()=>false,floor=()=>null,fits=()=>true,beside=()=>null,asIn=(s,f)=>f();'; awk '/^export const KEY/{p=1} p{print} p&&/^}/{exit}' $S/nav.js; } > nav.mjs
mkdir -p rooms; echo '{"type":"module"}' > package.json
for f in $S/rooms/*.js; do sed -e "s#from '../climbs.js'#from './climbs.mjs'#" $f > rooms/${f:t:r}.mjs; done; cp $S/climbs.js rooms/climbs.mjs
