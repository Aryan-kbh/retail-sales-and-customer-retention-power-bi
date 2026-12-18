from pathlib import Path
import pandas as pd,json
from playwright.sync_api import sync_playwright
d=pd.read_csv('data/Trade.csv').merge(pd.read_csv('data/Calendar.csv'))
c=pd.read_csv('data/Cohort.csv')
out=Path('previews/Loom.html')
out.write_text(Path('scripts/preview.html').read_text().replace('DATA_HERE',json.dumps([json.loads(Path('docs/pages.json').read_text()),d.to_dict('records'),c.to_dict('records')],separators=(',',':'))))
with sync_playwright() as pw:
    import os
    b=pw.chromium.launch(executable_path=os.getenv("CHROMIUM"),args=['--no-sandbox'])
    p=b.new_page(viewport=dict(width=1600,height=980))
    p.on('pageerror',lambda e: print(e))
    p.goto(out.resolve().as_uri())
    p.set_default_timeout(3000)
    for i in range(4):
        p.locator('nav button').nth(i).click()
        print(i,p.locator('strong').all_text_contents(),p.evaluate("Array.from(document.querySelectorAll('aside,section,header,article,nav')).filter(e=>e.scrollHeight>e.clientHeight||e.scrollWidth>e.clientWidth).map(e=>e.innerText.slice(0,45))"))
        p.locator('main').screenshot(path=f'previews/page{i+1}.png')
    p.evaluate('go(0)')
    p.select_option('[aria-label=Market]','UK')
    p.select_option('[aria-label=Month]','Nov')
    assert p.locator('strong').first.inner_text()=='£1,264,300.58'
    p.evaluate('go(1)')
    assert p.locator('strong').first.inner_text()=='£21,970.91'
    p.click('#toolbar button')
    p.evaluate('go(2)')
    p.select_option('[aria-label=Depth]','1 day')
    assert p.locator('strong').last.inner_text()=='629'
    p.evaluate('go(3)')
    assert p.locator('strong').first.inner_text()=='1,181'
    p.click('#toolbar button')
    p.locator('g[data-val="Under 30%"] rect').first.click()
    assert p.locator('strong').first.inner_text()=='20'
    p.click('#toolbar button')
    assert p.locator('strong').first.inner_text()=='1,774'
    for i in range(4):
        print('Empty combinations:',p.evaluate("""i=>{go(i);let cnt=0;for(let a of lists.Market)for(let b of (i<2?lists.Month:lists.Depth)){filters={Market:a,[i<2?'Month':'Depth']:b};render();if(document.querySelector('strong').innerText==='·')cnt++}reset();return cnt}""",i))
    print('Preview navigation, synced filters, totals, focus, reset PASS')
    b.close()
