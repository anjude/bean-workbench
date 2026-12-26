"""仅从已校验的本地题库生成内容审阅页，沿用 A 版离线交互。"""
import html,json,re
from pathlib import Path
plans=Path(__file__).resolve().parents[1]/'plans'
base=(plans/'好好说话·目录对照.html').read_text()
s=html.unescape(re.findall('srcdoc="([^"]*)"',base)[1])
records=json.loads((plans.parents[3]/'business-repo/backend-superone/scripts/gknow_talk/content.json').read_text())
names={r['talk_key']:r['content']['name'] for r in records if r['kind']==2}
items=sorted((r for r in records if r['kind']==1),key=lambda r:(r['display_order'],r['talk_key']))
topics=[]
ids=[]
spring=[]
for r in items:
 c=r['content']
 ids.append(r['talk_key'])
 if 'topic_spring' in c['topic_keys']:spring.append(r['talk_key'])
 row=[names[c['scene_keys'][0]],' '.join(c['tags'])]+[c[k] for k in ('question','answer','follow','reply','close','alt_label','alt_answer')]
 topics.append([html.escape(x) for x in row])
def js(data):return json.dumps(data,ensure_ascii=False)
s=s[:s.index('const topics=')]+'const topics='+js(topics)+'\n'+s[s.index('const root='):]
s=re.sub('const ids=.*','const ids='+js(ids),s)
s=re.sub('const spring=.*','const spring=new Set('+js(spring)+')',s)
s=s.replace('[c,k,q,f].join', 'topics[i].join').replace('...new Set(topics.map(t=>t[0]))',js(list(names.values()))[1:-1])
s=s.replace('这话<span>怎么说</span>才好？','这句话，<span>怎么说</span>？')
(plans/'好好说话·首批内容.html').write_text(s)
