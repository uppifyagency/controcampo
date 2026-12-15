"""Audit di un frontend statico locale con Chromium. Nessun servizio remoto."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import re
import time

PHASES = {'early':80,'during':180,'middle':340,'late':550}


def bindings(page, rules):
    """Check a unique, visible element rather than matching an unrelated menu item."""
    observed=[]
    for rule in rules:
        target=page.locator(rule['selector'])
        if target.count()!=1 or not target.is_visible():
            raise ValueError('Elemento assente, ambiguo o nascosto: '+rule['selector'])
        attr=rule.get('attribute')
        value=target.get_attribute(attr) if attr else ' '.join(target.inner_text().split())
        if value!=rule['equals']:
            raise ValueError(f"Stato incoerente {rule['selector']} / {attr}: {value!r}")
        observed.append(value)
    return observed


def inspect_motion(page, capture):
    start=time.monotonic()
    evidence=[]
    for phase,ms in PHASES.items():
        page.wait_for_timeout(max(0,ms-(time.monotonic()-start)*1000))
        file=capture.with_name(capture.name.replace('-during.',f'-{phase}.'))
        elapsed=round((time.monotonic()-start)*1000)
        page.screenshot(path=file,quality=78)
        visible=page.evaluate("""() => {
          const seen=e=>{const r=e.getBoundingClientRect()
            return r.width>0 && r.height>0 && r.bottom>0 && r.top<innerHeight &&
              r.right>0 && r.left<innerWidth && e.checkVisibility({opacityProperty:true,visibilityProperty:true})}
          return [...document.querySelectorAll('h1,h2,h3,button,a[href],[data-motif]')]
            .filter(seen).map(e=>e.dataset.motif||e.innerText.trim().slice(0,50)).filter(Boolean)
        }""")
        evidence.append(dict(phase=phase,elapsed=elapsed,sha=digest(file),visible=visible,
                             overlap=collisions(page)))
    return evidence


PROFILES = {'desktop':(1440,900), 'mobile':(390,844), 'small':(320,640), 'reduced':(390,844)}
DOM = """() => {
 const box=e=>e.getBoundingClientRect(), shown=e=>e.getClientRects().length && getComputedStyle(e).visibility!='hidden';
 const all=q=>[...document.querySelectorAll(q)].filter(shown);
 const titles=all('h1'), controls=all('button,a[href],input,select,textarea,[role=button]');
 const visible=e=>box(e).bottom>0 && box(e).top<innerHeight && box(e).right>0 && box(e).left<innerWidth;
 const tag=e=>(e.innerText||e.getAttribute('aria-label')||e.outerHTML).trim().slice(0,65);
 const points=controls.filter(e=>visible(e)&&box(e).width>0&&box(e).height>0&&!e.disabled);
 const covered=points.filter(e=>{
  let r=box(e),x=r.left+r.width/2,y=r.top+r.height/2;
  if(y<0||y>=innerHeight||x<0||x>=innerWidth)return false;
  const hit=document.elementFromPoint(x,y);return hit && !e.contains(hit) && !hit.contains(e) && !hit.closest('label');
 });
 const text=all('p,h1,h2,h3,button,a,small,label').filter(e=>e.innerText.trim() && visible(e));
 return {title:document.title, heading:titles.map(tag), overflow:document.documentElement.scrollWidth-innerWidth,
   assets:all('img').filter(i=>i.complete&&!i.naturalWidth).map(i=>i.getAttribute('src')),
   hidden:covered.map(tag), small:points.filter(e=>Math.min(box(e).width,box(e).height)<24).map(tag),
   clipped:text.filter(e=>['clip','hidden'].includes(getComputedStyle(e).overflowX)&&e.scrollWidth>e.clientWidth+3&&e.clientWidth).map(tag),
   tiny:text.filter(e=>parseFloat(getComputedStyle(e).fontSize)<12).map(tag),
   sizes:[...new Set(text.map(e=>Math.round(parseFloat(getComputedStyle(e).fontSize))))].sort((a,b)=>a-b),
   running:document.getAnimations().filter(a=>a.playState==='running'&&a.effect?.getTiming().iterations===Infinity).length,
   route:location.pathname.split('/').pop()+location.hash, height:document.documentElement.scrollHeight,
   motion:window.gsap?.globalTimeline?.getChildren(true,true,false).filter(t=>t.isActive()).length||0};
}"""


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inventory(site):
    return {p.relative_to(site).as_posix():digest(p) for p in sorted(site.rglob('*')) if p.is_file()}


def findings(metrics, reduced=False):
    errors, warnings = [], []
    if metrics['overflow']>1: errors.append('LAYOUT_OVERFLOW')
    if metrics['assets']: errors.append('MEDIA_BROKEN')
    if not metrics['title'].strip(): errors.append('PAGE_UNNAMED')
    if not metrics['heading']: warnings.append('HIERARCHY_NO_HEADING')
    if len(metrics['heading'])>1: warnings.append('HIERARCHY_MULTIPLE')
    for key,code in [('small','TOUCH_SMALL'),('tiny','TYPE_SMALL'),('clipped','TEXT_CLIP'),('hidden','CONTROL_COVERED')]:
        if metrics[key]: warnings.append(code)
    if reduced and (metrics['running'] or metrics['motion']): warnings.append('MOTION_REDUCED_REVIEW')
    return errors,warnings


def execute(p, s, capture=None):
    if 'click' in s:
        target=p.locator(s['click']).first
        if s.get('keyboard'): target.press('Enter')
        else: target.click()
    elif 'fill' in s: p.locator(s['fill']).fill(s['value'])
    elif 'select' in s: p.locator(s['select']).select_option(s['value'])
    elif 'press' in s: p.keyboard.press(s['press'])
    elif 'scroll' in s: p.evaluate('v=>scrollTo(0,(document.documentElement.scrollHeight-innerHeight)*v)',s['scroll'])
    elif 'reload' in s: p.reload()
    elif 'back' in s: p.go_back()
    elif 'open' in s:
        loc=s['open']
        if not re.fullmatch(r'#[a-zA-Z0-9_/-]+',loc): raise ValueError('Solo route locali')
        p.evaluate('v=>location.hash=v',loc)
    else: raise ValueError('Azione assente')
    frames=inspect_motion(p,capture) if capture else []
    p.wait_for_timeout(s.get('wait',650))
    if 'route' in s and not p.url.endswith(s['route']): raise ValueError('Destinazione inattesa: '+p.url)
    for expected in s.get('expect',[]):
        actual=p.locator(s.get('scope','body')).inner_text()
        if ' '.join(expected.lower().split()) not in ' '.join(actual.lower().split()):
            raise ValueError('Stato mancante: '+expected)
    for selector in s.get('visible',[]): p.locator(selector).first.wait_for(state='visible')


    return frames,bindings(p,s.get('bindings',[]))


def collisions(page):
    return page.evaluate("""() => {
      const shown=e=>e.checkVisibility({opacityProperty:true,visibilityProperty:true});
      const art=[...document.querySelectorAll('[data-motif]')].filter(shown);
      const lost=[];
      for(const e of document.querySelectorAll('h1,h2,h3,button,[role=button]')){
        if(!shown(e))continue;
        const r=e.getBoundingClientRect();
        if(!r.width||!r.height||r.bottom<0||r.top>innerHeight) continue;
        for(const m of art){
          if(e.contains(m)||m.contains(e))continue;
          const b=m.getBoundingClientRect();
          let w=Math.min(r.right,b.right)-Math.max(r.left,b.left);
          let h=Math.min(r.bottom,b.bottom)-Math.max(r.top,b.top);
          if(w>0 && h>0 && w*h/(r.width*r.height)>.2)
            lost.push(m.dataset.motif+' / '+(e.innerText||e.tagName).trim().slice(0,55));
        }
      }
      return lost;
    }""")


def contract(plan):
    steps=plan.get('steps',[])
    if not steps or not any(s.get('expect') for s in steps):
        raise ValueError('Definisci il percorso e il suo esito osservabile')
    if not any(s.get('motion') for s in steps):
        raise ValueError('Manca la prova del movimento')
    for step in steps:
        for rule in step.get('bindings',[]):
            if not isinstance(rule.get('equals'),str) or not rule.get('selector'):
                raise ValueError('Associazione senza selettore o valore')
    for item in plan.get('motifs',[]):
        states=item['states']
        valid={'home','scroll'}|{f'{i+1:02}' for i in range(len(steps))}
        if not item['selector'].strip() or len(set(states))<2 or not set(states)<=valid:
            raise ValueError('Il motivo visivo richiede almeno due stati distinti del percorso')


def observe(page,selector):
    return page.locator(selector).evaluate_all("""els=>els.map(e=>{
      const r=e.getBoundingClientRect();
      let shown=e.checkVisibility({opacityProperty:true,visibilityProperty:true});
      const style=getComputedStyle(e);
      return {tag:e.tagName,shown:shown && r.width>=8 && r.height>=8,
              inViewport:r.top<innerHeight && r.bottom>0 && r.right>0 && r.left<innerWidth,
              x:Math.round(r.x),y:Math.round(r.y),width:Math.round(r.width),height:Math.round(r.height),
              color:style.color,graphic:e instanceof SVGElement||e.matches('canvas,img,video')||
              !!e.querySelector('svg,canvas,img,video')||style.backgroundImage!='none'};
    }).filter(e=>e.shown).sort((a,b)=>Number(b.inViewport)-Number(a.inViewport))[0]||null""")



def audit(site, plan, out):
    from playwright.sync_api import sync_playwright
    from PIL import Image, ImageChops, ImageStat
    out.mkdir(parents=True,exist_ok=False)
    report=dict(files=inventory(site),plan=plan,profiles={},errors=[],warnings=[])
    contract(plan)
    report['bytes']=sum((site/name).stat().st_size for name in report['files'])
    if report['bytes']>plan.get('max_bytes',float('inf')):
        report['warnings'].append(['site','WEIGHT_BUDGET','bytes'])
    with sync_playwright() as pw:
        browser=pw.chromium.launch()
        for profile,(w,h) in PROFILES.items():
            dest=out/profile
            dest.mkdir()
            page=browser.new_page(viewport=dict(width=w,height=h),has_touch=w<500,
                                  reduced_motion='reduce' if profile=='reduced' else 'no-preference',offline=True)
            page.set_default_timeout(3700)
            page.on('pageerror',lambda e: report['errors'].append([profile,'JS_ERROR',str(e)[:260]]))
            rows=report['profiles'][profile]=[]
            def snap(name):
                metrics=page.evaluate(DOM)
                metrics['dominant']=page.evaluate("""() => {
                  const weights=[...document.images].map(e=>{
                    const r=e.getBoundingClientRect()
                    const area=Math.max(0,Math.min(innerHeight,r.bottom)-Math.max(0,r.top))*
                       Math.max(0,Math.min(innerWidth,r.right)-Math.max(0,r.left))
                    return [e.getAttribute('src'),area/(innerWidth*innerHeight)]})
                  return weights.filter(x=>x[1]>.22).sort((a,b)=>b[1]-a[1])[0]?.[0]||null
                }""")
                image=dest/(name+'.jpg')
                page.screenshot(path=image,quality=78)
                errors,warnings=findings(metrics,profile=='reduced')
                if metrics['dominant'] and any(r['dominant']==metrics['dominant'] and
                        r['route']!=metrics['route'] for r in rows):
                    warnings.append('IMAGE_REPRISE')
                metrics['motifs']={}
                for item in plan.get('motifs',[]):
                    if name not in item['states']: continue
                    key=item['selector']
                    hit=observe(page,key)
                    metrics['motifs'][key]=hit
                    if not hit: errors.append('MOTIF_LOST '+key)
                    elif item.get('graphic') and not hit['graphic']: errors.append('MOTIF_TEXT_ONLY '+key)
                    elif not hit['inViewport']: warnings.append('MOTIF_BELOW_FOLD')
                for code in errors: report['errors'].append([profile,code,name])
                for code in warnings: report['warnings'].append([profile,code,name])
                rows.append(dict(state=name,sha=digest(image),**metrics))
            try:
                page.goto((site/'index.html').resolve().as_uri())
                page.wait_for_timeout(1450)
                snap('home')
                page.evaluate('scrollTo(0,innerHeight*.82)')
                page.wait_for_timeout(750)
                snap('scroll')
                page.evaluate('scrollTo(0,0)')
                page.wait_for_timeout(600)
                for i,step in enumerate(plan['steps']):
                    label=f'{i+1:02}'
                    if step.get('motion') and profile in ('desktop','mobile'):
                        page.screenshot(path=dest/(label+'-before.jpg'),quality=78)
                        frames,values=execute(page,step,dest/(label+'-during.jpg'))
                    else: frames,values=execute(page,step)
                    snap(label)
                    rows[-1]['bindings']=values
                    if step.get('motion') and profile in ('desktop','mobile'):
                        ims=[Image.open(dest/(k+'.jpg')).convert('L').resize((120,80)) for k in (label+'-before',label+'-during',label)]
                        rows[-1]['frames']=frames
                        overlap=sorted({x for f in frames for x in f['overlap']})
                        if any(not f['visible'] for f in frames):
                            report['warnings'].append([profile,'MOTION_EMPTY_REVIEW',label])
                        rows[-1]['transient_overlap']=overlap
                        if overlap: report['warnings'].append([profile,'MOTION_OVERLAP',label])
                        rows[-1]['samples']={key:digest(dest/(label+'-'+key+'.jpg')) for key in ('before','during')}
                        rows[-1]['delta']=[round(ImageStat.Stat(ImageChops.difference(a,b)).mean[0],2) for a,b in zip(ims,ims[1:])]
                        if min(rows[-1]['delta'])<1: report['warnings'].append([profile,'MOTION_SAMPLE_WEAK',label])
                if len({r['route'] for r in rows})<3: report['warnings'].append([profile,'DEPTH_REVIEW','route'])
            except Exception as e:
                report['errors'].append([profile,'JOURNEY_FAILED',len(rows),str(e)[:460]])
                page.screenshot(path=dest/'failure.jpg',quality=75)
            finally: page.close()
        browser.close()

    (out/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
    return report


def verify(site, folder):
    data=json.loads((folder/'report.json').read_text())
    if data['files']!=inventory(site): raise ValueError('Build diversa dal design lint')
    if data['errors']: raise ValueError('Design lint con errori')
    contract(data['plan'])
    for profile in PROFILES:
        rows=data['profiles'][profile]
        if len(rows)!=2+len(data['plan']['steps']):raise ValueError('Percorso incompleto')
        for i,step in enumerate(data['plan']['steps']):
            row=rows[i+2]
            if row['state']!=f'{i+1:02}' or row.get('bindings')!=[r['equals'] for r in step.get('bindings',[])]:
                raise ValueError('Associazione di stato alterata')
            if step.get('motion') and profile in ('desktop','mobile'):
                frames=row.get('frames',[])
                if [f['phase'] for f in frames]!=list(PHASES):
                    raise ValueError('Fotogrammi incompleti')
                for f in frames:
                    if f['sha']!=digest(folder/profile/f"{i+1:02}-{f['phase']}.jpg"):
                        raise ValueError('Fotogramma di movimento alterato')
                for phase in ('before','during'):
                    if row['samples'][phase]!=digest(folder/profile/f'{i+1:02}-{phase}.jpg'):
                        raise ValueError('Fotogramma di movimento alterato')
        for row in rows:
            name=row['state']
            for item in data['plan'].get('motifs',[]):
                if name in item['states']:
                    hit=row['motifs'].get(item['selector'])
                    if not hit or not hit['shown'] or (item.get('graphic') and not hit['graphic']):
                        raise ValueError('Traccia visiva mancante')
            if not re.fullmatch('home|scroll|[0-9]+',name):raise ValueError('Stato sconosciuto')
            if findings(row,profile=='reduced')[0] or row['sha']!=digest(folder/profile/(name+'.jpg')):
                raise ValueError('Prova di design alterata o fallita')
    return data


def reviewed(site,folder):
    """Controlli vincolanti per il sigillo G, dopo la revisione visiva."""
    report=verify(site,folder)
    notes=json.loads((folder/'review.json').read_text())
    if not report['plan'].get('motifs') and not str(notes.get('no_motif','')).strip():
        raise ValueError('Dichiara il motivo visivo o documenta perché non si applica')
    if notes['report']!=digest(folder/'report.json'):
        raise ValueError('Revisione non riferita a questo report')
    def require_text(s):
        if not isinstance(s,str) or not s.strip():
            raise ValueError('Osservazione visiva assente')
    require_text(notes['reviewer'])
    for k in ('SOTD','SOTM'):
        item=notes[k]
        if not item['url'].startswith('https://'): raise ValueError('Riferimento non documentato')
        for field in ('observed','applied','difference'): require_text(item[field])
    if notes['SOTD']['url']==notes['SOTM']['url']: raise ValueError('Servono riferimenti distinti')
    for rule in {w[1] for w in report['warnings']}:
        require_text(notes['warnings'].get(rule))
    for k in ('hierarchy','identity','motion','continuity','mobile'):
        note=notes[k]
        require_text(note['observation'])
        if note['pass'] is not True: raise ValueError('Obiezione visiva aperta: '+k)
        profile,state=note['frame'].split('/')
        if not any(r['state']==state for r in report['profiles'][profile]):
            raise ValueError('Stato visivo inesistente')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('site',type=Path)
    parser.add_argument('plan',type=Path)
    parser.add_argument('out',type=Path)
    args=parser.parse_args()
    result=audit(args.site,json.loads(args.plan.read_text()),args.out)
    print(json.dumps(dict(errors=result['errors'],warnings=len(result['warnings'])),ensure_ascii=False))
    sys.exit(2 if result['errors'] else 0)


