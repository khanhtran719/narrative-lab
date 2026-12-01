#!/usr/bin/env python3
"""Small descriptive audit helper; no quality/similarity score or listening claim.
Run from any cwd: python3 audits/portfolio-04.1/text-analysis.py > /tmp/text-statistics.json
Compare with committed text-statistics.json. Gold excluded: overlapping CSV chunks
are not comparable prose paragraphs. Unicode NFC/casefold for searches only.
"""
import hashlib,json,re,statistics,unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
IDS=['FLAGSHIP-001','FLAGSHIP-002','FLAGSHIP-003','FLAGSHIP-003-V2','FLAGSHIP-004','PILOT-003-01','FLAGSHIP-005','FLAGSHIP-006','FLAGSHIP-007']
PATTERNS={'ban_biet_nhung':r'\bbạn biết[^.!?\n]*\bnhưng\b','khong_phai_ma':r'\bkhông phải[^.!?\n]*\bmà\b','lan_dau_tien':r'\blần đầu tiên\b','khi_con_lam_thue':r'\bkhi còn làm thuê\b','bay_gio_ban_hieu':r'\bbây giờ[ ,]+bạn hiểu\b','ban_khong_con':r'\bbạn không còn\b'}
result={'method':'UTF-8; preserve line numbers; drop blank/headings and full-line italic framing; remaining nonblank lines are paragraph units. Search NFC+casefold exact regex above; no stemming or synonym expansion. Sentence-boundary proxy split at .!?; dialogue starts quote/dash. Whitespace units are not Vietnamese linguistic words. Counts are descriptive, not quality evidence. Gold excluded.', 'patterns':PATTERNS,'scripts':[]}
for ident in IDS:
 p=ROOT/'projects'/ident/'final-script.md';b=p.read_bytes();lines=b.decode().splitlines()
 paras=[(n,l.strip()) for n,l in enumerate(lines,1) if l.strip() and not l.lstrip().startswith('#') and not (l.strip().startswith('*') and l.strip().endswith('*'))]
 lens=[len(s.split()) for _,s in paras];chapter=[(n,l) for n,l in enumerate(lines,1) if l.startswith('## ')]
 matches={k:[{'line':n,'count':len(re.findall(v,unicodedata.normalize('NFC',s).casefold()))} for n,s in paras if re.search(v,unicodedata.normalize('NFC',s).casefold())] for k,v in PATTERNS.items()}
 last=chapter[-1][0] if chapter else None
 endings=[{'chapter_line':n,'last_prose_line':max(j for j,s in paras if n<j<end)} for (n,_),end in zip(chapter,[n for n,_ in chapter[1:]]+[len(lines)+1])]
 result['scripts'].append({'id':ident,'path':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(b).hexdigest(),'lines':len(lines),'prose_whitespace_units':sum(lens),'paragraph_count':len(lens),'paragraph_median_units':statistics.median(lens),'paragraph_max_units':max(lens),'dialogue_paragraphs':sum(s.startswith(('“','"','—','–')) for _,s in paras),'sentence_start_ban_proxy':sum(bool(re.match(r'^[\s“"—–]*[Bb]ạn\b',s)) for _,t in paras for s in re.split(r'[.!?]+\s*',t)),'matches':matches,'chapter_end_lines':endings,'last_chapter_prose_units':sum(len(s.split()) for n,s in paras if n>last) if last else None,'last_chapter_money_marker_lines':[n for n,s in paras if last and n>last and re.search(r'\b(triệu|tỷ|vốn|lương|phải thu|phải trả|tiền|lợi nhuận)\b',s.casefold())]})
print(json.dumps(result,ensure_ascii=False,indent=2))
