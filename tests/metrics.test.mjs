import {test} from 'node:test'
import assert from 'node:assert/strict'
import {usageCounts,estimateUSD,median} from '../eval/metrics.mjs'
test('separa entrada normal, entrada en caché y salida',()=>{
 const counts=usageCounts({input_tokens:100,input_tokens_details:{cached_tokens:40},output_tokens:15})
 assert.deepEqual(counts,[60,40,15])
 assert.equal(estimateUSD(counts,['2','0.5','4']),0.0002)
})
test('las métricas ausentes no se presentan como gratuitas',()=>{
 assert.equal(usageCounts(undefined),null)
 assert.equal(usageCounts({input_tokens:4,output_tokens:1,input_tokens_details:{cached_tokens:5}}),null)
 assert.equal(estimateUSD([1,2,3],['2',undefined,'4']),null)
 assert.equal(median([]),null)
 assert.equal(median([9,1,4,2]),3)
})
