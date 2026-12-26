# Validação estática e lexical, sem chamar modelos ou rede.
from pathlib import Path
import json, re, sys
r=Path(__file__).resolve().parents[1]
c=r/'skills'/'mestre-da-copy'
checks=[]
def check(label, ok):
    checks.append((label,bool(ok)))
m=json.loads((r/'.claude-plugin'/'plugin.json').read_text(encoding='utf-8'))
check('manifest 2.0',m['version']=='2.0.0' and m['name']=='mestre-da-copy')
modules={p.relative_to(c/'references').with_suffix('').as_posix():p for p in (c/'references').glob('*/*.md')}
check('64 modules',len(modules)==64)
groups={k.split('/')[0] for k in modules}
check('8 groups of 8',len(groups)==8 and all(sum(k.startswith(g+'/') for k in modules)==8 for g in groups))
for k,p in modules.items():
    s=p.read_text(encoding='utf-8')
    check('module complete: '+k,all(h in s for h in ['## Acionamento','## Procedimento estratégico','## Exemplo de aplicação','## Critério de rejeição e aceite']))
route=json.loads((c/'routing.json').read_text(encoding='utf-8'))
routed=set(route['base'])
for name,entry in route['profiles'].items():
    used=set(entry['primary']+entry['conditional']); routed.update(used)
    check('routing: '+name,bool(entry['primary']) and used<=set(modules))
    p=r/'skills'/name/'SKILL.md'
    check('wrapper: '+name,p.is_file() and '$'+'{CLAUDE_PLUGIN_ROOT}/skills/mestre-da-copy/SKILL.md' in p.read_text(encoding='utf-8') and '$ARGUMENTS' in p.read_text(encoding='utf-8'))
check('100% routing coverage',routed==set(modules))
check('15 profiles',len(route['profiles'])==15)
check('16 skill definitions',len(list((r/'skills').glob('*/SKILL.md')))==16)
check('four agents',len(list((r/'agents').glob('*.md')))==4)
check('six templates',len(list((c/'templates').glob('*.md')))==6)
for p in [*(r/'skills').glob('*/SKILL.md'),*(r/'agents').glob('*.md')]:
    t=p.read_text(encoding='utf-8')
    check('frontmatter: '+p.relative_to(r).as_posix(),bool(re.match(r'^---\nname: [a-z0-9-]+\ndescription: "[^\n]+"\n---\n',t)))
fixtures=json.loads((r/'tests'/'editorial-fixtures.json').read_text(encoding='utf-8'))
check('20 behavioral fixtures',len(fixtures)==20 and len({f['id'] for f in fixtures})==20 and all(f['profile'] in route['profiles'] and f['prompt'] and f['expected'] for f in fixtures))
banned=[r'\bnão é só\b.{0,60}\bé\b',r'\binovador[ae]?[s]?\b',r'\brevolucion\w*\b',r'\bperfeit[oa]s?\b',r'\bno mundo de hoje\b',r'\bdesbloqueie seu potencial\b',r'\bgarante dobrar\b',r'\bgaranta resultados\b']
def passes(s): return not any(re.search(p,s,re.IGNORECASE) for p in banned)
for s in json.loads((r/'tests'/'lexical-samples.json').read_text(encoding='utf-8')):
    check('lexical fixture: '+s['id'],passes(s['text'])==s['pass'])
for label,ok in checks: print(('PASS' if ok else 'FAIL')+' '+label)
print(f'TOTAL {sum(ok for _,ok in checks)}/{len(checks)}')
print('OBS: fixtures comportamentais cadastradas, não executadas automaticamente por modelo; checagem lexical é limitada e não comprova eficácia comercial.')
sys.exit(0 if all(ok for _,ok in checks) else 1)
