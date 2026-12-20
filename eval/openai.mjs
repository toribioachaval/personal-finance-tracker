import {readFileSync} from 'node:fs'
import {interpret} from '../server.mjs'

import {usageCounts,estimateUSD,median} from './metrics.mjs'

const suite=process.argv[3]||'cases'
if(!['cases','variants'].includes(suite))throw Error('Elegí cases o variants')
const cases=JSON.parse(readFileSync(new URL(suite+'.json',import.meta.url),'utf8'))
const prices=['INPUT','CACHED','OUTPUT'].map(t=>process.env['USD_PER_MILLION_'+t])
const times=[],counts=[0,0,0]
let measured=0
const key=process.env.OPENAI_API_KEY?.trim()
if(process.argv[2]!=='--live'||!key){
  console.log('Sin llamadas. La evaluación de pago requiere --live y OPENAI_API_KEY.')
  process.exitCode=2
}else{
  let passed=0,attempted=0
  for(const [phrase,expected] of cases){
    attempted++
    try{
      const start=performance.now()
      const {proposal,error}=await interpret(phrase,key,fetch,'2026-03-01',usage=>{
        const tokens=usageCounts(usage)
        if(!tokens)return
        measured++
        tokens.forEach((n,i)=>counts[i]+=n)
      })
      if(error){
        console.error('Se interrumpió la evaluación por un error de servicio:',error)
        break
      }
      times.push(performance.now()-start)
      const diff=Object.keys(expected).filter(k=>k==='description'
        ? proposal.description.trim().toLowerCase()!==expected.description.toLowerCase()
        : proposal[k]!==expected[k])
      if(!diff.length)passed++
      console.log(attempted,diff.length?'Revisar '+diff.join(', '):'OK')
    }catch{
      console.error('Se interrumpió la evaluación. Revisá la conexión y el formato de respuesta.')
      break
    }
  }
  console.log('OpenAI: %d aciertos en %d casos previstos. Solicitudes: %d.',passed,cases.length,attempted)
  if(times.length)console.log('Mediana de respuestas válidas (ms):',median(times).toFixed(1))
  if(measured===attempted){
    console.log('Tokens de entrada sin caché, en caché y de salida:',counts)
    const cost=estimateUSD(counts,prices)
    console.log(cost===null?'Coste pendiente de tarifas':'Coste estimado USD '+cost.toFixed(6))
  }else console.log('Consumo incompleto. Revisá la facturación antes de repetir.')
  if(passed!==cases.length)process.exitCode=1
}
