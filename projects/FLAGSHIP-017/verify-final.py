"""Read-only narrative handover checks. Prints JSON; does not rewrite old receipts.

Run from repository root:
python3 projects/FLAGSHIP-017/verify-final.py
Arithmetic and file integrity only, never a literary/audience verdict.
"""
from pathlib import Path
from decimal import Decimal as D
import difflib
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import unquote

p = Path(__file__).resolve().parent
root = p.parent.parent
sha = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
load = lambda name: json.loads((p / name).read_text(), parse_float=D)
l, sup = load('ledger.json'), load('ledger-supplement.json')
checks = []
def check(name, observed, expected):
    checks.append({'check': name, 'observed': str(observed),
                   'expected': str(expected), 'pass': observed == expected})

# Replay the frozen verifier in isolation, retaining the original receipt on disk.
with tempfile.TemporaryDirectory(prefix='n017-replay-') as tmp:
    t = Path(tmp)
    for name in ['ledger.json', 'verify-ledger.py']:
        shutil.copyfile(p / name, t / name)
    run = subprocess.run([sys.executable, str(t / 'verify-ledger.py')],
                         capture_output=True, text=True, check=False)
    replay = json.loads((t / 'ledger-verification.json').read_text())
check('base ledger replay exit', run.returncode, 0)
check('base ledger receipt reproduced exactly', replay ==
      json.loads((p / 'ledger-verification.json').read_text()), True)

c = sup['A3-01']; months = l['months']; first = months[0]; last = months[-1]
receipts = sum(m['cash_receipts'] for m in months)
out = sum(m['purchases'] + m['rent'] + m['payroll_and_employment_budget'] +
          m['other_operating_payments'] + m['fiscal_reserve_transfer'] for m in months)
adv = last['closing_customer_advances'] - first['opening_customer_advances']
draws = sum(m['owner_draw'] for m in months)
check('actual receipts', receipts, c['actual_receipts'])
check('actual cash generation', receipts-out, c['actual_cash_generation_before_owner_draws'])
check('advance increase', adv, c['increase_in_customer_advances'])
check('adjusted generation', receipts-out-adv, c['advance_adjusted_cash_generation_before_owner_draws'])
check('77 historical field now defined', l['summary']['cash_generation_after_fiscal_reservation_before_draws'], receipts-out-adv)
check('actual increase after draws', receipts-out-draws, c['actual_cash_increase_after_draws'])
check('actual balance bridge', receipts-out-draws, last['closing_operating_cash']-first['opening_operating_cash'])
check('adjusted increase after draws', receipts-out-adv-draws, c['advance_adjusted_cash_increase_after_draws'])
check('adjusted balance bridge', receipts-out-adv-draws, l['summary']['cash_net_of_unfulfilled_advances_before_any_fiscal_shortfall']-first['opening_operating_cash'])
closing = sup['closing_order_group']
check('explicit closing advance assumption', closing['undelivered_order_face_value']*closing['assumed_aggregate_advance_fraction'], closing['advances_received'])
check('closing advances match ledger', closing['advances_received'], last['closing_customer_advances'])
check('undelivered consideration remaining', closing['undelivered_order_face_value']-closing['advances_received'], closing['remaining_contract_value_not_yet_collected'])
b = sup['bus_cake']; sep = next(m for m in months if m['month']==b['month'])
sold = b['options']['drawn_bus_selected']; unsold=b['options']['raised_bus_not_sold']
check('September count subset', b['delivered_cakes']+b['remaining_september_whole_cakes'], sep['whole_cakes_delivered'])
check('September revenue subset', sold['sold_price']+b['remaining_september_whole_cake_sales'], sep['whole_cake_sales'])
check('bus revenue already included', sold['sold_price'], b['revenue_already_included'])
check('no added revenue', b['increment_to_base_revenue'], 0)
check('finishing allocation difference minutes', unsold['allocated_finishing_minutes_approximately']-sold['allocated_finishing_minutes'], 75)
check('quote difference million VND, not profit', unsold['quoted_price']-sold['sold_price'], D('0.16'))
lowest = min(months, key=lambda m:m['closing_operating_cash'])
check('lowest month-end', lowest['month'], sup['month_end_liquidity']['month'])
check('lowest closing cash', lowest['closing_operating_cash'], sup['month_end_liquidity']['lowest_month_end_operating_cash'])
check('base ledger unchanged', sha(p/'ledger.json'), sup['base_ledger_sha256'])
check('draft unchanged', sha(p/'draft-v1.md'), 'b0477b72d4a3e426926fda50de15fa65ddaa871571e6b2ea71061bea4a4b4020')

manifest = json.loads((p/'baseline-manifest.json').read_text())
protected_errors = [name for name,h in manifest['files'].items()
                    if not (root/name).is_file() or sha(root/name)!=h]
check('protected baseline files unchanged', protected_errors, [])
state = json.loads((p/'project-state.json').read_text())
registered_errors=[]
for key, artifact in state['artifacts'].items():
    for rec in [artifact, *artifact['history']]:
        path=p/rec['path']
        if not path.is_file() or sha(path)!=rec['sha256']:
            registered_errors.append(key+':'+rec['path'])
check('registered artifacts and history match recorded hashes', registered_errors, [])

broken=[]
for path in sorted(p.glob('*.md')):
    for link in re.findall(r'\[[^\]]*\]\(([^)]+)\)', path.read_text()):
        if '://' in link or link.startswith('#'):
            continue
        target=unquote(link.split('#',1)[0].strip('<>'))
        if target and not (path.parent/target).exists():
            broken.append({'file':path.name,'target':target})
check('local markdown file links resolve (no remote or anchor validation)', broken, [])

text=(p/'final-script.md').read_text()
check('chapter sequence', re.findall(r'^## (\d+)\.',text,re.M), [str(i) for i in range(1,9)])
check('meta sentence removed', 'Không có cảnh một vị khách cứu tiệm' in text, False)
check('brownie setup and callback', text.count('brownie'), 2)
def body_units(s):
    return len('\n'.join(line for line in s.splitlines()
                         if line.strip() and not line.startswith(('#','*'))).split())
units=body_units(text); draft=(p/'draft-v1.md').read_text()
ops=difflib.SequenceMatcher(None,draft.splitlines(),text.splitlines()).get_opcodes()
delta={'removed_or_replaced_lines':sum(j-i for tag,i,j,k,n in ops if tag!='equal'),
       'added_or_replacement_lines':sum(n-k for tag,i,j,k,n in ops if tag!='equal'),
       'body_units_delta':units-body_units(draft)}
inputs=['final-script.md','draft-v1.md','ledger.json','ledger-supplement.json',
        'research.md','revision-log.md','editorial-raw-1.json','integrity-raw-1.json',
        'editorial-execution-1.json','integrity-execution-1.json','verify-final.py']
result={'result':'PASS' if all(c['pass'] for c in checks) else 'FAIL',
        'checks':checks, 'base_ledger_arithmetic_checks':replay['count'],
        'additional_checks':len(checks),'protected_files_checked':len(manifest['files']),
        'inputs_sha256':{name:sha(p/name) for name in inputs},
        'duration':{'body_whitespace_units':units,'draft_body_whitespace_units':body_units(draft),
                    'count_method':'exclude title, framing and chapter headings; whitespace split, not lexical Vietnamese words',
                    'predeclared_units_per_minute':[220,250],
                    'estimated_minutes':[round(units/250,2),round(units/220,2)],
                    'measured_reading':'NOT RUN'},
        'revision_size':delta,
        'limits':'No market, legal compliance, safety, source re-retrieval, human listening or literary validation. Month-end arithmetic is not daily liquidity. Textual judgment recorded separately by author.'}
print(json.dumps(result,ensure_ascii=False,indent=2))
raise SystemExit(0 if result['result']=='PASS' else 1)
