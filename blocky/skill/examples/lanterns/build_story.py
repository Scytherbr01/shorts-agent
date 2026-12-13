import json
HN=-4.8  # standing line in front of north houses
cast={
 "me":{"shirt":"#2fb0a8","pants":"#2b3a55","hair":"short","hairColor":"#6b3f1f","freckles":True,"scale":0.85},
 "mom":{"shirt":"#c0504d","pants":"#3a2e26","hair":"long","hairColor":"#6b3f1f","blush":True},
 "leo":{"skin":"#8d5a3a","shirt":"#e07a3b","stripes":"#f4efe4","hair":"curly","hairColor":"#1d1a1a","scale":0.85},
 "bell":{"skin":"#f6d5b5","shirt":"#7a4a9c","pants":"#4a3a5a","hair":"bun","hairColor":"#d0d0d0","glasses":True,"scale":0.95},
 "baker":{"shirt":"#f0ece2","pants":"#555555","apron":True,"hat":"baker","hair":"short","hairColor":"#5a3a22","mustache":True,"scale":1.05},
 "neighbor":{"skin":"#e0ac7e","shirt":"#46a35b","pants":"#3a2e26","hat":"cap","hatColor":"#3b5bd9","hair":"short"},
 "dog":{"kind":"dog"},
}
north=[("h1",-36),("h2",-27),("bell",-18),("h3",-9),("home",0),("h4",9),("leo",18),("h5",27),("h6",36)]
south=[("s1",-27),("s2",-18),("bakery",-9),("s3",0),("s4",9),("s5",18),("s6",27)]
houses=[{"id":i,"x":x,"side":"n"} for i,x in north]+[{"id":i,"x":x,"side":"s"} for i,x in south]
for h in houses:
    if h["id"]=="bakery": h.update(sign="BAKERY",awning="#c0392b",counter=True,color="#d6c3a0",roof="#6d2f22",windows=[])
    if h["id"]=="home": h.update(color="#c98b52",roof="#3d4a5a",doorColor="#2f5d8a")
    if h["id"]=="bell": h.update(color="#b9a47e",roof="#5b3a28",doorColor="#7a3b8c")
    if h["id"]=="leo": h.update(color="#c46a4a",doorColor="#2f6b3a")
world={"houses":houses,"tower":[-47,0],"trees":[[-42,-11],[42,-11],[-40,11],[40,11],[31.5,-11,0.8]]}
L=lambda d: d
S=[]
def shot(at, **k): k["at"]=at; S.append(k)
crowdDay={"n":14,"center":[-4,0.5],"spread":[13,2.6],"faces":["happy","grin","neutral","happy"],"anims":["idle","wave","lookAround","nod","idle"],"seed":5,"look":[0,0]}
shot(0, note="establish street", time="day", crowd=crowdDay, cam={"pos":[-30,9,5],"to":[-15,5.5,3],"look":[-4,2,-5],"lookTo":[2,2.2,-6],"fov":50})
shot(3, note="lantern by the door", time="day", cam={"on":"lantern:home","shot":"close","angle":28,"push":1})
shot(11, note="family, lantern glows", time="dusk", actors=[{"id":"mom","pos":[-1.6,HN],"rot":15,"face":"happy","anim":"nod"},{"id":"me","pos":[0.6,HN+0.3],"rot":-15,"face":"grin","anim":"wave"}], cam={"on":"house:home","shot":"full","angle":-18,"push":1,"y":-0.6})
shot(20, note="lie -> dark", time="night", lanterns={"*":"on","h4":{"mode":"goOff","at":1.0}}, actors=[{"id":"neighbor","pos":[8.2,HN],"rot":45,"faceAt":[[0,"smug"],[1.05,"shocked"]],"talk":True}], cam={"pos":[11.6,2.5,-0.6],"to":[11.0,2.45,-1.4],"look":[8.6,2.3,-6.2]})
shot(28, note="honest town market", time="day", crowd={"n":16,"center":[-9,1.2],"spread":[7,2.2],"faces":["happy","grin","happy","neutral"],"anims":["idle","wave","nod","cheer"],"seed":9,"look":[-9,8]}, actors=[{"id":"baker","pos":[-10.6,5.0],"rot":180,"face":"happy","anim":"hold","hold":{"type":"bread","n":2}}], cam={"on":"house:bakery","shot":"wide","orbit":24,"y":-0.5})
shot(35, note="mostly", time="day", actors=[{"id":"baker","pos":[-10.6,5.0],"rot":180,"face":"smug","anim":"cross"}], cam={"on":"baker","shot":"close","angle":12,"push":1,"shake":2})
shot(36, note="Mrs Bell", time="dusk", actors=[{"id":"bell","pos":[-18.6,HN],"rot":10,"face":"happy","anim":"wave","talk":False}], lanterns={"*":"on","bell":"pulse"}, cam={"on":"bell","shot":"full","angle":-30,"push":1})
shot(44, note="baker lantern flickers", time="dusk", lanterns={"*":"on","bakery":"flicker"}, actors=[{"id":"baker","pos":[-10.4,5.2],"rot":180,"face":"grin","anim":"offer","hold":{"type":"bread","n":2}}], cam={"pos":[-6.6,2.6,1.2],"to":[-7.0,2.5,2.2],"look":[-9.3,2.2,6.2]})
shot(50, note="bread is fresh", time="dusk", lanterns={"*":"on","bakery":"flicker"}, actors=[{"id":"baker","pos":[-10.4,5.2],"rot":180,"face":"grin","anim":"offer","talk":True,"hold":{"type":"bread","n":2}}], cam={"on":"baker","shot":"close","angle":-35,"push":1})
shot(56, note="Leo intro", time="day", actors=[{"id":"leo","pos":[17.4,HN+0.3],"rot":0,"face":"grin","anim":"wave"}], cam={"on":"leo","shot":"medium","angle":20,"push":1})
shot(61, note="Leo lantern blinks", time="night", lanterns={"*":"on","leo":{"mode":"blink","rate":4}}, actors=[{"id":"leo","pos":[17.0,HN],"rot":25,"face":"worried","anim":"nervous","talk":True}], cam={"pos":[20.8,1.4,-1.6],"to":[20.2,1.6,-2.4],"look":[17.6,2.1,-6]})
shot(66, note="not scared", time="night", lanterns={"*":"on","leo":{"mode":"blink","rate":5}}, actors=[{"id":"leo","pos":[17.0,HN],"rot":0,"face":"scared","anim":"scared","talk":True}], cam={"on":"leo","shot":"close","angle":-10,"push":1,"shake":2.5})
shot(70, note="only one rule", time="dusk", cam={"pos":[-22,0.8,0.5],"to":[-22,4.5,0.5],"look":[8,3,-4],"fov":48})
shot(74, note="never cover", time="night", lanterns={"*":"on","bell":"flicker"}, props=[{"type":"cloth","pos":[-17.95,3.35,-6.45],"color":"#5b2a6b"}], cam={"on":"lantern:bell","shot":"extreme","angle":-20,"push":1,"y":0.3})
shot(78, note="weird part", time="night", actors=[{"id":"me","pos":[1.0,-3.2],"rot":0,"face":"suspicious","talk":True}], cam={"on":"me","shot":"close","angle":0,"push":1})
shot(82, note="who lights them", time="night", cam={"pos":[4,15,9],"to":[-8,13,9],"look":[0,1,-5],"lookTo":[-10,1,-5],"fov":50})
shot(87, note="before the town", time="dawn", hideWorld=True, lanterns={"props":"pulse"}, props=[{"type":"lanternPost","pos":[x,0,z]} for x in range(-30,31,10) for z in (-6,6)], cam={"pos":[-14,2.2,0],"to":[6,2.6,0],"look":[0,2,-6],"lookTo":[20,2,-6]})
shot(96, note="Me? last night - home exterior", time="night", cam={"on":"house:home","shot":"wide","angle":10,"push":1})
shot(99, note="kitchen", time="night", set="kitchen", actors=[{"id":"mom","pos":[-1.4,1.6],"rot":55,"face":"suspicious","anim":"hips","talk":False},{"id":"me","pos":[1.3,1.4],"rot":-55,"face":"worried","crumbs":True}], cam={"pos":[0.3,3.4,9.5],"to":[0.2,3.0,8.4],"look":[0,1.7,0.5],"fov":52})
shot(102, note="who ate the cookie", time="night", set="kitchen", actors=[{"id":"mom","pos":[-1.4,1.6],"rot":55,"face":"suspicious","anim":"point","talk":True},{"id":"me","pos":[1.3,1.4],"rot":-55,"face":"worried","crumbs":True}], cam={"on":"mom","shot":"close","angle":-15,"push":1})
shot(106, note="not me", time="night", set="kitchen", actors=[{"id":"me","pos":[1.3,1.4],"rot":-55,"face":"grin","talk":True,"crumbs":True,"anim":"shrug"},{"id":"mom","pos":[-1.4,1.6],"rot":55,"face":"suspicious","anim":"hips"}], cam={"on":"me","shot":"close","angle":15,"push":1})
shot(110, note="lantern stayed bright", time="night", lanterns={"*":"on","home":"pulse"}, cam={"on":"lantern:home","shot":"extreme","angle":-25,"push":1})
shot(115, note="mom looks at lantern", time="night", actors=[{"id":"mom","pos":[-0.7,HN],"rot":20,"headTo":[0.05,-6.6],"headUp":15,"face":"suspicious"},{"id":"me","pos":[1.5,HN+0.4],"rot":-25,"face":"worried","crumbs":True}], cam={"pos":[-3.8,2.4,-0.6],"to":[-3.4,2.4,-1.2],"look":[0.2,2.2,-5.6]})
shot(120, note="then at me", time="night", actors=[{"id":"mom","pos":[-0.7,HN],"rot":50,"headTo":[1.5,-4.4],"face":"suspicious"},{"id":"me","pos":[1.5,HN+0.4],"rot":-25,"face":"worried","crumbs":True}], cam={"on":"mom","shot":"close","angle":-5,"push":1})
shot(123, note="crumbs on shirt", time="night", actors=[{"id":"me","pos":[1.5,HN+0.4],"rot":0,"face":"worried","crumbs":True},{"id":"mom","pos":[-0.7,HN],"rot":50,"face":"suspicious"}], cam={"pos":[1.5,1.7,-1.2],"to":[1.5,1.5,-2.2],"look":[1.5,1.25,-4.4],"shake":0.5})
shot(130, note="didn't eat it", time="night", actors=[{"id":"me","pos":[1.5,HN+0.4],"rot":0,"face":"worried","anim":"shake","talk":True,"crumbs":True}], cam={"on":"me","shot":"close","angle":-8,"push":1})
shot(134, note="my dog did", time="night", set="kitchen", actors=[{"id":"dog","pos":[1.0,2.4],"rot":-20,"anim":"wag"}], props=[{"type":"crumbs","pos":[301.0,0.15,2.9]}], cam={"pos":[0.6,1.4,6.4],"to":[0.7,1.2,5.4],"look":[1.0,0.7,2.4]})
shot(137, note="next morning lanterns die", time="dawn", lanterns={"*":{"mode":"goOff","at":1.0,"stagger":0.14}}, cam={"pos":[-26,10,7],"to":[-22,8.5,6],"look":[2,1.5,-4],"fov":50})
shot(147, note="all at once - townsfolk shocked", time="dawn", lanterns={"*":"off"}, crowd={"n":12,"center":[-6,-2],"spread":[3,2],"faces":["shocked","scared","surprised","worried"],"anims":["scared","armsUp","lookAround","idle"],"seed":12,"look":"cam"}, cam={"pos":[-6,2.6,5],"to":[-6,2.6,3.5],"look":[-6,1.8,-2],"fov":55})
shot(150, note="except one", time="dawn", lanterns={"*":"off","home":"on"}, cam={"pos":[-15,2.8,-1.5],"to":[-4,2.6,-2.8],"look":[-6,2.5,-6.6],"lookTo":[0.05,2.55,-6.58]})
shot(152, note="ours", time="dawn", lanterns={"*":"off","home":"pulse"}, cam={"on":"lantern:home","shot":"extreme","angle":0,"push":1,"y":0.2})
shot(153, note="whole town at our door", time="dawn", lanterns={"*":"off","home":"pulse"}, crowd={"n":22,"center":[0.5,0.3],"spread":[6,3.2],"faces":["surprised","suspicious","worried","shocked","neutral"],"anims":["idle","lookAround","point","idle","cross"],"seed":4,"look":[-0.6,-7]}, actors=[{"id":"mom","pos":[-2.0,-5.9],"rot":0,"face":"worried"},{"id":"me","pos":[-0.4,-5.9],"rot":0,"face":"scared","anim":"nervous"},{"id":"dog","pos":[0.6,-5.6],"rot":10,"anim":"tilt"}], cam={"pos":[2,6,5.5],"to":[1.5,5,4],"look":[-0.8,1.8,-6],"fov":52})
shot(162, note="what we know", time="dawn", lanterns={"*":"off","home":"pulse"}, actors=[{"id":"me","pos":[-0.4,-5.9],"rot":0,"faceAt":[[0,"worried"],[1.4,"smug"]]}], cam={"on":"me","shot":"close","angle":0,"push":1,"shake":0.6})
story={"title":"The Lanterns Never Lie 🏮","time":"day","tail":1.4,"cast":cast,"world":world,"shots":S}
json.dump(story,open(__import__('sys').argv[1] if len(__import__('sys').argv)>1 else "story.json","w"),indent=1,ensure_ascii=False)
print(len(S),"shots")
