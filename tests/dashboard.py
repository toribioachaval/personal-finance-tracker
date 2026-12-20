from playwright.sync_api import sync_playwright
from local_server import local_server
import shutil

with local_server(), sync_playwright() as w:
    b = w.chromium.launch(executable_path=shutil.which('chromium'))
    page = b.new_page(viewport=dict(width=1366,height=768))
    page.set_default_timeout(3500)
    page.on('dialog', lambda d: d.accept())
    page.goto('http://127.0.0.1:3141')
    csv = """ID,Status,Direction,Finished on,Source amount (after fees),Source currency,Target name,Category
TRANSFER-1,COMPLETED,OUT,2026-05-02,800,EUR,Sol Giuliana,General
TRANSFER-2,COMPLETED,OUT,2026-04-02,100,USD,Interactive Brokers,General
TRANSFER-3,COMPLETED,OUT,2026-05-02,200,EUR,Interactive Brokers,General
CARD-4,COMPLETED,OUT,2026-05-01,15,EUR,Celebreak,Entertainment
TRANSFER-5,COMPLETED,OUT,2026-04-05,10,EUR,Sol,General
TRANSFER-6,COMPLETED,OUT,2026-05-03,50,EUR,Interactive Brokers,General"""
    page.set_input_files('#files',dict(name='sample.csv',mimeType='text/csv',buffer=csv.encode()))
    page.wait_for_selector('#list .row')
    assert page.inner_text('#eur').startswith('825,00')
    assert page.inner_text('#bars').startswith('Sin categorizar')
    assert 'Sol' == page.locator('#list span').first.inner_text()
    assert 'Deporte' in page.inner_text('#bars')
    print('Local desktop category y',page.locator('#breakdown').bounding_box()['y'])
    page.click('#review')
    assert page.locator('#list .row').count()==1
    page.locator('#list select').first.select_option('Otros')
    assert page.locator('#list .row').count()==0
    page.select_option('#filter','Alquiler')
    assert 'Sol Giuliana' in page.inner_text('#list')
    assert page.inner_text('#eur').startswith('825,00')
    page.click('#invest')
    assert page.inner_text('#eur').startswith('342,00')
    summary=page.inner_text('#bars')
    assert '250,00' in summary and '92,00' in summary
    page.locator('#list select').first.select_option('Compras')
    assert page.inner_text('#eur').startswith('292,00')
    page.click('#expenses')
    assert page.inner_text('#eur').startswith('875,00')
    assert page.input_value('#filter')=='Alquiler'
    page.select_option('#filter','Deporte')
    page.locator('#list select').first.select_option('Otros')
    page.evaluate("""() => {
      const rows=JSON.parse(localStorage.getItem('saldo.v1'))
      rows[0].k='Sin categorizar'
      delete rows[0].transfer
      localStorage.setItem('saldo.v1',JSON.stringify(rows))
    }""")
    page.reload()
    page.click('#allDates')
    assert 'Alquiler' in page.inner_text('#bars')
    assert 'Deporte' not in page.inner_text('#bars')
    for width in [390,320]:
        page.set_viewport_size(dict(width=width,height=800))
        print('Local width, scroll width, category y',width,page.evaluate('document.documentElement.scrollWidth'),page.locator('#breakdown').bounding_box()['y'])
    print('Dashboard OK')
