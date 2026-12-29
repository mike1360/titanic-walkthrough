// Pictures squeezed on the graphics card itself, four by four pixels at a time. A colour picture then takes a quarter of its room (BC7, the one mode with 16 steps between two colours) and a relief picture half (BC5: two numbers for the slope). A card that cannot read such pictures keeps them as they were.
import * as THREE from 'three'
import { FullScreenQuad } from 'three/examples/jsm/postprocessing/Pass.js'
const glsl = String.raw, HEAD = glsl`precision highp float; precision highp int; precision highp sampler2D;
uniform sampler2D t; uniform int lod; uniform vec2 size,at; out uvec4 o; vec4 c[16];
void load(){ ivec2 b=(ivec2(gl_FragCoord.xy)-ivec2(at))*4,m=ivec2(size)-1; for(int i=0;i<16;i++) c[i]=texelFetch(t,min(b+ivec2(i&3,i>>2),m),lod); }
`
const COLOUR = HEAD + glsl`uniform bool plain; int k[16];
vec3 enc(vec3 v){ return mix(v*12.92,1.055*pow(max(v,vec3(.0031308)),vec3(1./2.4))-.055,step(.0031308,v)); }
// a colour in seven bits a channel, and one last bit that the four channels share
vec4 stored(vec4 e,out ivec4 v,out int p){ ivec4 a=clamp(ivec4(round(e*.5)),0,127),b=clamp(ivec4(round((e-1.)*.5)),0,127); vec4 x=vec4(a*2),y=vec4(b*2+1),dx=(x-e)*vec4(1.,1.,1.,.3),dy=(y-e)*vec4(1.,1.,1.,.3); if(dot(dx,dx)<=dot(dy,dy)){ v=a; p=0; return x; } v=b; p=1; return y; }
float fit(vec4 a,vec4 b){ vec4 d=b-a; float n=dot(d,d),e=0.; for(int i=0;i<16;i++){ float s=n>0.?clamp(round(dot(c[i]-a,d)/n*15.),0.,15.):0.; k[i]=int(s); vec4 r=a+d*(s/15.)-c[i]; e+=dot(r,r); } return e; }
void main(){ load(); vec4 m=vec4(0.); for(int i=0;i<16;i++){ c[i]=vec4(plain?c[i].rgb:enc(c[i].rgb),c[i].a)*255.; m+=c[i]; } m/=16.;
  mat4 q=mat4(0.); for(int i=0;i<16;i++){ vec4 d=c[i]-m; q+=outerProduct(d,d); }   // the line through the block's colours along which they differ most
  vec4 v=vec4(1.,1.,1.,.5); for(int i=0;i<8;i++){ v=q*v; float l=length(v); if(l<1e-6) break; v/=l; } if(length(v)<1e-6||dot(v,v)>1.5) v=vec4(.577,.577,.577,0.);
  float lo=1e9,hi=-1e9; for(int i=0;i<16;i++){ float s=dot(c[i]-m,v); lo=min(lo,s); hi=max(hi,s); } vec4 e0=clamp(m+v*lo,0.,255.),e1=clamp(m+v*hi,0.,255.);
  ivec4 a,b; int p,s; float was=fit(stored(e0,a,p),stored(e1,b,s));
  for(int turn=0;turn<2;turn++){ float aa=0.,ab=0.,bb=0.; vec4 A=vec4(0.),B=vec4(0.); for(int i=0;i<16;i++){ float w=float(k[i])/15.,u=1.-w; aa+=u*u; ab+=u*w; bb+=w*w; A+=u*c[i]; B+=w*c[i]; } float det=aa*bb-ab*ab; if(det<1e-3) break;   // the two ends moved to where they fit all sixteen best
    ivec4 a2,b2; int p2,s2,old[16]=k; float now=fit(stored(clamp((A*bb-B*ab)/det,0.,255.),a2,p2),stored(clamp((B*aa-A*ab)/det,0.,255.),b2,s2)); if(now>=was){ k=old; break; } was=now; a=a2; b=b2; p=p2; s=s2; }
  if(k[0]>7){ ivec4 x=a; a=b; b=x; int y=p; p=s; s=y; for(int i=0;i<16;i++) k[i]=15-k[i]; }   // the first pixel's top bit is not stored, so it has to be nought
  uvec4 A=uvec4(a),B=uvec4(b); o=uvec4(64u|A.r<<7|B.r<<14|A.g<<21|(B.g&15u)<<28, B.g>>4|A.b<<3|B.b<<10|A.a<<17|B.a<<24|uint(p)<<31, uint(s)|uint(k[0])<<1, uint(k[8])); for(int i=1;i<8;i++){ o.z|=uint(k[i])<<(4*i); o.w|=uint(k[i+8])<<(4*i); } }`
const RELIEF = HEAD + glsl`uvec2 one(int n){ float lo=255.,hi=0.; for(int i=0;i<16;i++){ float v=c[i][n]*255.; lo=min(lo,v); hi=max(hi,v); } hi=round(hi); lo=round(lo); uvec2 r=uvec2(uint(hi)|uint(lo)<<8,0u); float d=hi-lo; if(d<.5) return r;
  for(int i=0;i<16;i++){ int s=16+3*i,n1=int(clamp(round((hi-c[i][n]*255.)/d*7.),0.,7.)); uint q=n1==0?0u:n1==7?1u:uint(n1+1); if(s<32){ r.x|=q<<s; if(s>29) r.y|=q>>(32-s); } else r.y|=q<<(s-32); } return r; }
void main(){ load(); o=uvec4(one(0),one(1)); }`
const quad = new FullScreenQuad(), mk = f => new THREE.RawShaderMaterial({ glslVersion: THREE.GLSL3, uniforms: { t: { value: null }, lod: { value: 0 }, size: { value: new THREE.Vector2() }, at: { value: new THREE.Vector2() }, plain: { value: false } }, vertexShader: 'in vec3 position; void main(){ gl_Position=vec4(position.xy,0.,1.); }', fragmentShader: f, depthTest: false, depthWrite: false, blending: THREE.NoBlending })
const colour = mk(COLOUR), relief = mk(RELIEF), from = new THREE.ExternalTexture()
export function squeezer(R) {
  const G = R.getContext(), x7 = G.getExtension('EXT_texture_compression_bptc'), x5 = G.getExtension('EXT_texture_compression_rgtc'); if (!x7 || !x5 || !G.getExtension('EXT_color_buffer_float')) return null
  // id: the picture as it came, with its smaller copies (n of them, w by h the largest). what: 'colour', 'plain' (three numbers that are no colour) or 'slope' (two). wait: comes back a little later. Gives the squeezed picture; the first one is left to the caller
  return async (id, w, h, n, what, wait) => {
    const T = G.TEXTURE_2D, kind = what === 'colour' ? x7.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT : what === 'plain' ? x7.COMPRESSED_RGBA_BPTC_UNORM_EXT : x5.COMPRESSED_RED_GREEN_RGTC2_EXT, m = what === 'slope' ? relief : colour, L = []; let x = 0, y = 0, off = 0, high = 0; colour.uniforms.plain.value = what === 'plain'
    for (let l = 0; l < n; l++) { const a = Math.max(1, w >> l), b = Math.max(1, h >> l), q = { l, a, b, w: Math.ceil(a / 4), h: Math.ceil(b / 4), x, y, off }; L.push(q); off += q.w * q.h * 16; high = Math.max(high, y + q.h); if (l) y += q.h; else x = q.w }
    const t = new THREE.WebGLRenderTarget(x + (n > 1 ? L[1].w : 0), high, { format: THREE.RGBAIntegerFormat, type: THREE.UnsignedIntType, internalFormat: 'RGBA32UI', depthBuffer: false, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter }), buf = G.createBuffer()
    const was = R.getRenderTarget(), auto = R.autoClear; R.autoClear = false; from.sourceTexture = id; m.uniforms.t.value = from; quad.material = m
    for (const q of L) { m.uniforms.lod.value = q.l; m.uniforms.size.value.set(q.a, q.b); m.uniforms.at.value.set(q.x, q.y); t.viewport.set(q.x, q.y, q.w, q.h); R.setRenderTarget(t); quad.render(R) }
    G.bindBuffer(G.PIXEL_PACK_BUFFER, buf); G.bufferData(G.PIXEL_PACK_BUFFER, off, G.STREAM_COPY); for (const q of L) G.readPixels(q.x, q.y, q.w, q.h, G.RGBA_INTEGER, G.UNSIGNED_INT, q.off); G.bindBuffer(G.PIXEL_PACK_BUFFER, null); R.setRenderTarget(was); R.autoClear = auto; from.sourceTexture = null
    const done = G.fenceSync(G.SYNC_GPU_COMMANDS_COMPLETE, 0); G.flush(); do await wait(); while (G.getSyncParameter(done, G.SYNC_STATUS) !== G.SIGNALED); G.deleteSync(done); t.dispose()   // not before the card has finished, or everything would stand still for it
    const out = G.createTexture(); R.state.bindTexture(T, out); G.texStorage2D(T, n, kind, w, h); G.bindBuffer(G.PIXEL_UNPACK_BUFFER, buf); for (const q of L) G.compressedTexSubImage2D(T, q.l, 0, 0, q.a, q.b, kind, q.w * q.h * 16, q.off); G.bindBuffer(G.PIXEL_UNPACK_BUFFER, null); G.deleteBuffer(buf); return out
  }
}
