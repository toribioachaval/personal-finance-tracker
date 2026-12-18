import {readFileSync} from 'node:fs'
import {interpret} from '../server.mjs'

const cases=JSON.parse(readFileSync(new URL('cases.json',import.meta.url),'utf8'))
const key=process.env.OPENAI_API_KEY?.trim()
if(process.argv[2]!=='--live'||!key){
  console.log('Sin llamadas. La evaluación de pago requiere --live y OPENAI_API_KEY.')
  process.exitCode=2
}else{
  let passed=0,attempted=0
  for(const [phrase,expected] of cases){
    attempted++
    try{
      const {proposal,error}=await interpret(phrase,key,fetch,'2026-03-01')
      if(error){
        console.error('Se interrumpió la evaluación por un error de servicio:',error)
        break
      }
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
  if(passed!==cases.length)process.exitCode=1
}
