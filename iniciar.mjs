import { createInterface } from 'node:readline/promises'
import { Writable } from 'node:stream'
import { stdin, stdout } from 'node:process'
import { app } from './server.mjs'

async function readKey() {
  if (!stdin.isTTY || !stdout.isTTY) {
    console.error('Abrí una terminal interactiva para iniciar Saldo.')
    process.exit(1)
  }
  const muted = new Writable({write(_chunk, _encoding, done) { done() }})
  const prompt = createInterface({input: stdin, output: muted, terminal: true, historySize: 0})
  prompt.on('SIGINT', () => {
    prompt.close()
    process.exit(130)
  })
  stdout.write('Pegá tu clave de OpenAI y pulsá Enter. La entrada queda oculta.\nEnter sin clave inicia el modo local.\n')
  try {
    return (await prompt.question('')).trim()
  } catch {
    console.error('Entrada interrumpida.')
    process.exit(1)
  } finally {
    prompt.close()
  }
}

const key = await readKey()
if (key && !/^sk-[a-zA-Z0-9_-]{16,}$/.test(key)) {
  console.error('Formato de clave inesperado. Volvé a iniciar y pegá solo la clave.')
  process.exit(1)
}
const server = app({key})
server.on('error', () => {
  console.error('No se pudo abrir el puerto 3141. Cerrá la sesión anterior de Saldo.')
  process.exitCode = 1
})
server.listen(3141,'127.0.0.1', () => {
  console.log(key ? 'Clave cargada. Se verificará al usar OpenAI.' : 'Modo local.')
  console.log('Abrí http://127.0.0.1:3141 y usá Ctrl+C para cerrar.')
})
