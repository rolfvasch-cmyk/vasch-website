# Extra FAQ's op /thuisbatterij/ n.a.v. concurrentie-analyse (Solar Green, Batterij Thuis, MyBattery). Idempotent.
import json,os,html
B=os.path.join(os.path.dirname(__file__),'..','vasch-site','content')
F=os.path.join(B,'thuisbatterij.html');M=os.path.join(B,'manifest.json')
QA=[("Kan ik mijn bestaande zonnepanelen en omvormer houden?","Meestal wel. Een AC-gekoppelde thuisbatterij heeft een eigen omvormer en komt aan de wisselstroomkant van uw installatie. Uw huidige omvormer blijft dan gewoon staan. Is die oud of aan vervanging toe, dan kan een hybride omvormer met DC-koppeling efficiënter zijn."),
("Hoe lang duurt het installeren van een thuisbatterij?","Meestal is de installatie binnen één dag klaar. Vooraf bekijken wij uw meterkast, zodat er op de dag zelf geen verrassingen zijn."),
("Werkt een thuisbatterij ook bij een 1-fase aansluiting?","Ja. Er zijn 1-fase en 3-fase thuisbatterijen. Bij een 1-fase aansluiting kiest u een 1-fase batterij, die wat minder vermogen kan leveren. Heeft u 3-fase, dan kan een 3-fase batterij meer vermogen leveren en de belasting over de fasen verdelen.")]
h=open(F,encoding='utf-8').read()
if 'data-tbfp' not in h:
    anchor='<details><summary>Hoe lang gaat een thuisbatterij mee?</summary>'
    assert anchor in h
    add=''.join(f'<details data-tbfp><summary>{q}</summary><p>{a}</p></details>' for q,a in QA)
    h=h.replace(anchor,add+anchor,1);open(F,'w',encoding='utf-8').write(h);print('faq html +3')
m=json.load(open(M,encoding='utf-8'));e=m['thuisbatterij']
e['title']='Thuisbatterij laten installeren: kosten en advies | Van Asch'
ld=e['ld']
if QA[0][0] not in ld:
    d=json.loads(ld);graph=d['@graph'] if isinstance(d,dict) and '@graph' in d else (d if isinstance(d,list) else [d])
    fp=[x for x in graph if x.get('@type')=='FAQPage'][0]
    fp['mainEntity']+= [{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in QA]
    e['ld']=json.dumps(d,ensure_ascii=False);print('faq ld +3')
json.dump(m,open(M,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
