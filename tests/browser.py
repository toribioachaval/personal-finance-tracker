from playwright.sync_api import sync_playwright
from contextlib import contextmanager
from pathlib import Path
import os
import shutil
import subprocess
import time
from urllib.request import urlopen

@contextmanager
def local_server():
    root = Path(__file__).resolve().parents[1]
    env = dict(os.environ, OPENAI_API_KEY='')
    process = subprocess.Popen(['node', 'server.mjs'], cwd=root, env=env)
    try:
        for _ in range(60):
            if process.poll() is not None:
                raise RuntimeError('No arrancó el servidor')
            try:
                with urlopen('http://127.0.0.1:3141/api/status', timeout=1) as response:
                    if response.read() == b'{"enabled":false}':
                        break
            except OSError:
                time.sleep(.05)
        else:
            raise RuntimeError('No se pudo iniciar Saldo sin clave')
        yield
    finally:
        process.terminate()
        process.wait()


with local_server(), sync_playwright() as w:
 b=w.chromium.launch(executable_path=shutil.which('chromium'))
 p=b.new_page();p.set_default_timeout(2500);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 url='http://127.0.0.1:3141'
 p.goto(url);p.wait_for_selector('#privacy');assert not p.is_visible('#ai')
 p.fill('#phrase','en abril gasté 800 mas de alquiler');p.click('#ask button');p.click('#reply button');assert '800,00' in p.inner_text('#eur')
 p.route('**/api/status',lambda route:route.fulfill(json={'enabled':True}))
 p.reload()
 proposal=dict(action='add',description='Dentista',date='2025-04',category='Salud',amount=300,currency='EUR')
 sent=[]
 def stub(r):
  sent.append(r.request.post_data_json)
  r.fulfill(json={'proposal':proposal})
 p.route('**/api/interpret',stub)
 phrase='Me olvidé de incluir los 300 euros del dentista en abril de 2025'
 p.fill('#phrase',phrase);p.click('#ai');p.wait_for_selector('#reply button')
 assert sent==[dict(phrase=phrase)] and 'Dentista' not in p.inner_text('#list')
 p.click('#reply button:last-child');assert 'Dentista' not in p.inner_text('#list')
 p.click('#ai');p.click('#reply button:first-child')
 assert p.inner_text('#eur').startswith('300,00')
 proposal.update(action='recategorize',date='',category='Otros',amount=None)
 p.fill('#phrase','Lo del dentista va en Otros');p.click('#ai');p.wait_for_selector('#reply button')
 assert 'Salud' in p.inner_text('#bars')
 p.click('#reply button:first-child');assert 'Otros' in p.inner_text('#bars')
 p.unroute('**/api/interpret')
 pending=[]
 p.route('**/api/interpret',lambda r:pending.append(r))
 with p.expect_request('**/api/interpret'):p.click('#ai')
 p.fill('#phrase','otra frase')
 pending[0].fulfill(json={'proposal':proposal})
 p.wait_for_selector('#ai:enabled');assert not p.inner_text('#reply')
 p.fill('#amount','12,50');p.select_option('#kind','Supermercado')
 p.fill('#when','2025-04-22');p.click('#manual button')
 assert p.inner_text('#eur').startswith('312,50')
 assert not errors,errors
 # Separate browser profiles stand in for an installation and its replacement.
 source=b.new_page()
 source.goto(url)
 examples=sorted((Path(__file__).resolve().parents[1]/'examples').glob('*.csv'))
 source.on('dialog',lambda dialog:dialog.accept())
 source.set_input_files('#files',examples)
 source.wait_for_selector('#list select')
 assert source.inner_text('#eur').startswith('1136,00')
 source.set_input_files('#files',examples)
 source.wait_for_function("document.querySelector('#reply').textContent.includes('Sin cambios')")
 assert source.locator('#list select').count()==4
 source.fill('#phrase','La transferencia a Sol fue por el alquiler')
 source.click('#ask button');source.click('#reply button')
 assert 'Alquiler' in source.inner_text('#bars')
 with source.expect_download() as download:
  source.click('#save')
 restored=b.new_page()
 restored.goto(url)
 restored.on('dialog',lambda dialog:dialog.accept())
 restored.set_input_files('#restore',download.value.path())
 restored.wait_for_function("document.querySelector('#reply').textContent.includes('Guardado')")
 restored.fill('#start','2026-02-01');restored.fill('#end','2026-03-31')
 assert restored.inner_text('#eur').startswith('1136,00')
 assert 'Alquiler' in restored.inner_text('#bars')
 print('UI OK')
