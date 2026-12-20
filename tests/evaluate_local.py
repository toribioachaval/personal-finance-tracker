"""Comprueba el resultado de confirmar cada propuesta en un perfil desechable."""
from datetime import datetime, timezone
import json
from statistics import median
from pathlib import Path
import shutil
from playwright.sync_api import sync_playwright
from local_server import local_server

cases = json.loads((Path(__file__).resolve().parents[1]/'eval/cases.json').read_text())
cases += json.loads((Path(__file__).resolve().parents[1]/'eval/variants.json').read_text())
times = []
passed = 0
with local_server(), sync_playwright() as w:
    browser = w.chromium.launch(executable_path=shutil.which('chromium'))
    page = browser.new_page(timezone_id='UTC')
    page.clock.set_fixed_time(datetime(2026,3,1,12,tzinfo=timezone.utc))
    page.goto('http://127.0.0.1:3141')
    page.set_default_timeout(2000)
    for phrase, expected in cases:
        page.evaluate("""localStorage.setItem('saldo.v1',JSON.stringify(
          ['Sol','Lidl'].map(t=>({t,id:t,n:1000,d:'2026-03-01',c:'EUR',k:'Otros',bank:'Wise'}))
        ))""")
        page.reload()
        page.fill('#phrase',phrase)
        times.append(page.evaluate('''() => {
            const start = performance.now()
            document.querySelector('#ask button').click()
            return performance.now()-start
        }'''))
        button = page.locator('#reply button').first
        actual = {'action':'clarify'}
        if button.count():
            button.click()
            rows = page.evaluate("JSON.parse(localStorage.getItem('saldo.v1'))")
            if len(rows)==3:
                x = rows[-1]
                actual = dict(action='add',amount=x['n']/100,currency=x['c'],category=x['k'],date=x['d'])
            else:
                changed = [x for x in rows if x['k']!='Otros']
                if len(changed)==1:
                    x = changed[0]
                    actual = dict(action='recategorize',description=x['t'],category=x['k'],date='',amount=None)
        else:
            assert page.inner_text('#reply')
        ok = actual==expected
        print('OK' if ok else 'FALLO', phrase)
        passed += ok
    print(f'Local: {passed}/{len(cases)}')
    print(f'Mediana local {median(times):.2f} ms, máximo {max(times):.2f} ms. Coste API 0 USD.')
    assert passed == len(cases)
