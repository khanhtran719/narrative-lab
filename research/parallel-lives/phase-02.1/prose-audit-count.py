"""Reproduce literal phrase counts; no prose-quality score. Run from repo root."""
import hashlib, json, pathlib, re
root = pathlib.Path(__file__).resolve().parents[3]
files = [f'projects/FLAGSHIP-{n:03}/final-script.md' for n in (14,15,16,17)]
files += [f'research/parallel-lives/phase-01/experiments/samples/Q{n}.md' for n in ('08','55','21','70','89','94','82')]
files += ['research/parallel-lives/phase-01/review-execution/revisions/Q82-r1.md']
patterns = {'ban_nhan_ra_rang':r'\bbạn nhận ra rằng\b','ban_nhan_ra':r'\bbạn nhận ra\b','lan_dau_tien':r'\blần đầu tiên\b','khong_phai':r'\bkhông phải\b','ban_da_biet':r'\bbạn đã biết\b','chua_hieu':r'\bchưa hiểu\b','lich':r'\blịch\b'}
rows=[]
for rel in files:
 p=root/rel;raw=p.read_bytes();t=re.sub(r'\s+',' ',raw.decode()).casefold()
 rows.append({'path':rel,'sha256':hashlib.sha256(raw).hexdigest(),'counts':{k:len(re.findall(v,t)) for k,v in patterns.items()}})
print(json.dumps({'scope':'12 full markdown files including titles/framing; literal casefold + whitespace normalization; overlapping categories not summed; Q82-r1 is derivative, not independent work','patterns':patterns,'files':rows},ensure_ascii=False,indent=2))
