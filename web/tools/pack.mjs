// pack.mjs in.glb out.glb [texture coordinate bits]: compresses a room for the web. Light kept at the corners has 12 bits a colour: with 8, dim walls turned green and purple in patches. Places are left exactly as tjoin.py wrote them, so that no gap opens between surfaces.
import { NodeIO } from '@gltf-transform/core'; import { ALL_EXTENSIONS, EXTMeshoptCompression } from '@gltf-transform/extensions'; import { reorder, quantize } from '@gltf-transform/functions'; import { MeshoptEncoder, MeshoptDecoder } from 'meshoptimizer'; import { statSync } from 'fs'
const [, , a, b, uv = 16] = process.argv; await MeshoptEncoder.ready; await MeshoptDecoder.ready
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder, 'meshopt.decoder': MeshoptDecoder }), d = await io.read(a), pattern = /^(?!POSITION)/
await d.transform(reorder({ encoder: MeshoptEncoder, target: 'size' }), quantize({ pattern, patternTargets: pattern, quantizeTexcoord: +uv, quantizeNormal: 10, quantizeColor: 12 }))
d.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({ method: EXTMeshoptCompression.EncoderMethod.QUANTIZE })
await io.write(b, d); console.log(`${(statSync(a).size / 1e6).toFixed(2)} MB → ${(statSync(b).size / 1e6).toFixed(2)} MB`)
