import test from 'node:test'
import assert from 'node:assert/strict'
import * as T from 'three'
const {collectLights,selectLights}=await import('./sidelight.js').catch(e=>{if(e.code==='ERR_MODULE_NOT_FOUND')return {};throw e})
test('two sides of the same glass only provide one source',()=>{
 const glass=new T.Mesh(new T.PlaneGeometry(1,2));glass.userData.mat='lead1'
 glass.position.set(2,1,0);glass.updateMatrix()
 const g=new T.Group();g.add(glass,glass.clone())
 const lights=collectLights('saloon',g,[])
 assert.equal(lights.length,1)
 assert.equal(lights[0].p.x,2)
 assert.equal(collectLights('stairs2',g,[]).length,0)
})
test('daylight does not leak through a bulkhead or stay on at night',()=>{
 const lights=[{p:new T.Vector3(1,1,1),room:3,size:.32}]
 const u=Array.from({length:4},()=>new T.Vector4())
 selectLights(lights,new T.Vector3(),3,false,u)
 assert.equal(u[0].w,.32)
 selectLights(lights,new T.Vector3(),2,false,u)
 assert.equal(u[0].w,0)
 selectLights(lights,new T.Vector3(),3,true,u)
 assert.equal(u[0].w,0)
})
