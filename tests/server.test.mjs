import test from 'node:test'
import assert from 'node:assert/strict'
import {app,validProposal} from '../server.mjs'

const example={action:'add',amount:25,currency:'EUR',date:'2026-02-28',description:'Dentista',category:'Salud'}
async function setup(t,request,key='fake-for-test'){
 const server=app({request,key})
 await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve))
 t.after(()=>server.close())
 const origin='http://127.0.0.1:'+server.address().port
 const post=(input,source=origin)=>fetch(origin+'/api/interpret',{
  method:'POST',headers:{origin:source,'content-type':'application/json'},body:JSON.stringify(input)})
 return {post,origin}
}
test('validates amount, category, dates and action',()=>{
 assert.ok(validProposal(example))
 assert.ok(validProposal({...example,date:'2026-04'}))
 assert.ok(validProposal({...example,date:'',amount:null,action:'recategorize'}))
 for(const bad of [{date:'2026-02-29'},{date:''},{amount:0},{amount:-5},{amount:0.001},{amount:null},{currency:'JPY'},{category:'??'},{action:'delete'},{csv:'extra'}]){
  assert.equal(validProposal({...example,...bad}),false)
 }
})
test('offline mode keeps secrets and files private',async t=>{
 const {origin,post}=await setup(t,()=>assert.fail(),'')
 assert.deepEqual(await (await fetch(origin+'/api/status')).json(),{enabled:false})
 for(const path of ['/.env','/server.mjs','/.git/config','/examples/wise.csv'])assert.equal((await fetch(origin+path)).status,404)
 assert.equal((await post({phrase:'hola'})).status,503)
})
test('rejects cross-origin, oversized and extra fields before sending',async t=>{
 let calls=0
 const {post}=await setup(t,()=>calls++)
 assert.equal((await post({phrase:'test'},'https://example.org')).status,403)
 for(const input of [{phrase:' '},{phrase:'a'.repeat(501)},{phrase:'hola',transactions:[]}])assert.equal((await post(input)).status,400)
 assert.equal(calls,0)
})
test('sends only phrase as user input and returns proposal',async t=>{
 const phrase='Ayer pagué 25 en el dentista'
 const {post}=await setup(t,async(url,options)=>{
  assert.equal(url,'https://api.openai.com/v1/responses')
  const payload=JSON.parse(options.body)
  assert.equal(payload.input,phrase)
  assert.equal(payload.store,false)
  assert.equal(payload.text.format.strict,true)
  return Response.json({status:'completed',output:[{type:'message',content:[{type:'output_text',text:JSON.stringify(example)}]}]})
 })
 const response=await post({phrase})
 assert.deepEqual(await response.json(),{proposal:example})
})
test('invalid output, refusal and service failures leave no actionable response',async t=>{
 const cases=[
  Response.json({status:'completed',output:[{type:'message',content:[{type:'output_text',text:'{}'}]}]}),
  Response.json({status:'completed',output:[{type:'message',content:[{type:'refusal'}]}]}),
  new Response('sensitive diagnostic',{status:401}),
  new Response('',{status:429})
 ]
 const {post}=await setup(t,async()=>cases.shift())
 for(const error of ['invalid','invalid','credentials','limit','provider']){
  const response=await post({phrase:'test'})
  assert.deepEqual(await response.json(),{error})
 }
})
