// La API incluye los tokens en caché en el total de entrada.
export function usageCounts(usage){
  const input=usage?.input_tokens
  const cached=usage?.input_tokens_details?.cached_tokens??0
  const output=usage?.output_tokens
  if(![input,cached,output].every(n=>Number.isSafeInteger(n)&&n>=0)||cached>input)return null
  return [input-cached,cached,output]
}

export function estimateUSD(counts,prices){
  if(!counts||prices.length!==3||!prices.every(p=>typeof p==='string'&&/^\d+(\.\d+)?$/.test(p)&&Number.isFinite(Number(p))))return null
  return counts.reduce((cost,n,i)=>cost+n*Number(prices[i]),0)/1_000_000
}

export function median(values){
  const sorted=[...values].sort((a,b)=>a-b)
  const mid=Math.floor(sorted.length/2)
  return sorted.length?(sorted[mid]+sorted[sorted.length-1-mid])/2:null
}
