import json, sys
# Your Bell Rings When You're Missed: every house has a tiny bell by the door that rings whenever somebody is missing you.
# New renderer features: per shot "windows": {"houseId": "dark"|"on"|{"mode":"goOn","at":s}} and "dings" (bell sounds), bell "swingRate".
cast={
 "me":{"shirt":"#f2b233","pants":"#2b3a55","hair":"short","hairColor":"#3a2a1f","freckles":True,"scale":0.85},
 "dog":{"kind":"dog"},
 "mom":{"skin":"#f2c79b","shirt":"#4a8f6a","pants":"#3a2e46","hair":"long","hairColor":"#3a2a1f"},
 "rose":{"skin":"#f2d2b6","shirt":"#d46a9a","pants":"#5a4a6a","hair":"bun","hairColor":"#d8d8d8","glasses":True,"blush":True},
 "nell":{"skin":"#f6d5b5","shirt":"#f4efe6","pants":"#3a2e26","hair":"bun","hairColor":"#c0703a","hat":"baker","apron":True},
 "pike":{"skin":"#e8b98f","shirt":"#2f6fb0","pants":"#444","hair":"short","hairColor":"#8a8a8a","mustache":True,"glasses":True},
 "bro":{"skin":"#e8b98f","shirt":"#c0562f","pants":"#3b3b3b","hair":"short","hairColor":"#9a9a9a","mustache":True,"hat":"cap"},
 "tia":{"skin":"#a8693f","shirt":"#ff6fc8","pants":"#7a4a8a","hair":"pigtails","hairColor":"#1d1a1a","scale":0.8},
}
KIDS=[("#3fcf5a","curly","#c0703a","#f6d5b5"),("#a35bd6","short","#1d1a1a","#a8693f"),("#ff8a2a","pigtails","#6b3f1f","#f2c79b"),
      ("#2fb0a8","spiky","#e0c050","#f6d5b5"),("#e03b3b","long","#1d1a1a","#8a5a3a"),("#4a7fd0","short","#6b3f1f","#f2c79b"),
      ("#f4d03f","bun","#c0703a","#a8693f"),("#8fd14f","curly","#1d1a1a","#f6d5b5")]
for i,(sh,hr,hc,sk) in enumerate(KIDS): cast[f"g{i}"]={"skin":sk,"shirt":sh,"hair":hr,"hairColor":hc,"scale":0.68}
H=[]
def h(id,x,side,color,**o): d={"id":id,"x":x,"side":side,"color":color}; d.update(o); H.append(d)
h("home",0,"n","#6fa8c8",doorColor="#c0392b",roof="#3d4a5a")
h("pike",-9,"n","#c98b52",doorColor="#2f5d8a"); h("rose",9,"n","#e0a0b0",doorColor="#8a3a6a",roof="#6d2f42"); h("n4",18,"n","#b9a47e",doorColor="#4a6a2a"); h("n5",-18,"n","#c46a4a",roof="#4a3b33")
h("old",33,"n","#6e6a66",doorColor="#3a3430",roof="#2a2626")
h("bakery",-9,"s","#e8c9a0",sign="BAKERY",awning="#c0392b",counter=True)
h("tia",0,"s","#d9c27a",doorColor="#c0397a"); h("s3",9,"s","#a6784c"); h("s4",18,"s","#9c6b4e"); h("s5",-18,"s","#8f8f99")
HX={d["id"]:(d["x"],d["side"]) for d in H}
world={"houses":H,"tower":[-30,0,90],
 "trees":[[-27,-9],[-27,9],[26,-10],[26,10],[27.5,-8.5],[39,-9],[40,-3],[38,8],[30,9]]}
def bellpos(hid):
    x,s=HX[hid]; return [x-2.3,2.95,-6.72] if s=="n" else [x+2.3,2.95,6.72]
def P(t,x,y,z,**o): d={"type":t,"pos":[x,y,z]}; d.update(o); return d
def bells(ring=None,rate=14):
    ring=ring or {}; out=[]
    for d in H:
        if d["id"]=="bakery": pass
        sw=ring.get(d["id"],0); out.append(P("bell",*bellpos(d["id"]),scale=0.24,swing=sw,swingRate=rate,color="#8a7a5a" if d["id"]=="old" else "#e0b030"))
    return out
def bcam(hid,dist=2.0,fov=42,dy=0.0,side=0.0,push=0.4):
    x,y,z=bellpos(hid); sg=1 if z<0 else -1
    return {"pos":[x+side,y-0.35+dy,z+sg*dist],"to":[x+side*0.8,y-0.3+dy,z+sg*(dist-push)],"look":[x,y-0.25,z],"fov":fov}
S=[]
OLD={"old":"dark"}
def shot(at,**k):
    k["at"]=at; k.setdefault("time","day"); k.setdefault("props",[])
    k["props"]=bells(k.pop("ring",None),k.pop("rate",14))+k["props"]
    w=dict(OLD); w.update(k.get("windows",{})); k["windows"]=w
    L=k.setdefault("lanterns",{"*":"on"}); L.setdefault("old","off")
    S.append(k)
DING=lambda rate=4,start=0,dur=99:{"rate":rate,"start":start,"dur":dur}

# 0 In this world,
shot(0,time="dusk",cam={"pos":[-12,8,5.5],"to":[-6,7.2,5.2],"look":[3,1,-3],"fov":60})
# 3 every house has a tiny bell by the front door.
shot(3,time="dusk",cam=bcam("home",3.4,46,push=1.2))
# 13 And it rings
shot(13,time="dusk",ring={"home":0.9},dings=DING(4,0.1,1.6),cam=bcam("home",1.9,42,push=0.3))
# 18 whenever somebody, somewhere, is missing you.
shot(18,time="dusk",actors=[{"id":"me","pos":[-0.4,-4.4],"rot":10,"face":"happy","anim":"point","headUp":25}],ring={"home":0.7},dings=DING(3,0,1.5),
     cam={"on":"me","shot":"medium","angle":20,"push":1})
# 22 Grandma Rose has eleven grandkids,
K=[{"id":f"g{i}","pos":[9+(-2.6+i*0.75),-3.6+(0.5 if i%2 else -0.2)],"rot":0,"face":["happy","grin"][i%2],"anim":["wave","cheer","jump","idle"][i%4]} for i in range(8)]
shot(22,actors=[{"id":"rose","pos":[7.9,-5.0],"rot":0,"face":"happy","anim":"armsUp"}]+K,ring={"rose":0.8},dings=DING(5,0.2),
     cam={"pos":[9,3.2,3.6],"to":[8.8,3.0,2.8],"look":[8.6,1.2,-4.6],"fov":58})
# 27 so her bell rings all day long.
shot(27,ring={"rose":1},dings=DING(6),clock=9,clockSpin=2,cam=bcam("rose",2.0,44,push=0.2))
# 34 Baker Nell's bell rings every morning at six,
shot(34,time="dawn",actors=[{"id":"nell","pos":[-7.8,5.0],"rot":180,"face":"happy","anim":"hold","hold":"bread"}],ring={"bakery":0.8},dings=DING(4,0.3,2.0),
     cam={"on":"nell","shot":"medium","angle":-20,"push":1})
# 42 because the whole town misses her bread.
shot(42,time="dawn",crowd={"n":6,"center":[-9,0.6],"spread":[4.5,0.6],"faces":["happy","grin","neutral"],"anims":["idle","point","wave","lookAround"],"seed":5,"look":[-9,6]},
     actors=[{"id":"nell","pos":[-9.6,4.8],"rot":180,"face":"grin","anim":"offer","hold":"bread"}],ring={"bakery":1},dings=DING(5),
     cam={"pos":[-9,8.5,-1.8],"to":[-9,8.0,-1.2],"look":[-9,1.0,4.4],"fov":56})
# 49 Mister Pike's bell only rings once a year,
shot(49,time="dusk",actors=[{"id":"pike","pos":[-10.4,-4.8],"rot":0,"face":"neutral","anim":"idle","headUp":20}],cam={"on":"pike","shot":"medium","angle":-15,"push":1})
# 57 on his birthday.
shot(57,time="dusk",actors=[{"id":"pike","pos":[-10.4,-4.8],"rot":0,"faceAt":[[0,"surprised"],[0.5,"happy"]],"anim":"hold","hold":"cake"}],ring={"pike":0.9},dings=[0.35],
     cam={"on":"pike","shot":"medium","angle":15,"push":1})
# 60 That's his brother,
shot(60,time="dusk",hideWorld=True,actors=[{"id":"bro","pos":[80,3],"rot":180,"face":"sad","anim":"hold","hold":"photo"}],props=[P("pond",80,0,10,r=9),P("bench",78.2,0,2.6,rot=180)],
     cam={"on":"bro","shot":"medium","angle":25,"push":1})
# 63 far away across the sea.
shot(63,time="dusk",hideWorld=True,actors=[{"id":"bro","pos":[80,3],"rot":180,"face":"sad","anim":"idle"}],props=[P("pond",80,0,10,r=9),P("bench",78.2,0,2.6,rot=180)],
     cam={"pos":[80,2.6,-4.5],"to":[80,3.6,-6.5],"look":[80,1.2,6],"fov":60})
# 68 There's only one rule.
shot(68,actors=[{"id":"me","pos":[0.2,-4.2],"rot":0,"face":"neutral","anim":"pointUp"}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 72 Never, ever stop somebody else's bell.
shot(72,actors=[{"id":"g1","pos":[8.5,-5.3],"rot":-20,"face":"smug","anim":"pointUp"},{"id":"rose","pos":[7.2,-4.3],"rot":40,"face":"angry","anim":"hips"}],ring={"rose":0.6},dings=DING(4),
     cam={"pos":[10.6,1.9,-1.4],"to":[10.2,1.9,-1.8],"look":[7.9,1.5,-5.2],"fov":58})
# 78 Here's the weird part.
shot(78,actors=[{"id":"me","pos":[0.2,-4.2],"rot":0,"face":"suspicious","anim":"lean"}],cam={"on":"me","shot":"close","angle":20,"push":1})
# 82 The bell never tells you who is missing you.
shot(82,time="dusk",actors=[{"id":"nell","pos":[-7.8,5.0],"rot":180,"face":"suspicious","anim":"idle","headUp":25}],ring={"bakery":0.6},dings=DING(3),
     cam={"on":"nell","shot":"medium","angle":10,"push":1})
# 91 You just have to guess.
shot(91,time="dusk",actors=[{"id":"pike","pos":[-10.6,-4.6],"rot":10,"face":"suspicious","anim":"shrug"}],cam={"on":"pike","shot":"close","angle":-10,"push":1})
# 96 Me?
shot(96,actors=[{"id":"me","pos":[-0.4,-4.5],"rot":0,"face":"happy","anim":"wave"}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 97 My bell has never rung.
shot(97,actors=[{"id":"me","pos":[-1.6,-4.7],"rot":30,"face":"sad","anim":"idle","headUp":35}],
     cam={"pos":[-0.2,1.5,-1.9],"to":[-0.3,1.6,-2.3],"look":[-2.0,1.9,-6.0],"fov":58})
# 102 Not once.
shot(102,cam=bcam("home",1.5,40,push=0.5))
# 104 Mom says that's because I never go anywhere,
shot(104,set="kitchen",actors=[{"id":"mom","pos":[0.9,2.2],"rot":-40,"face":"happy","anim":"shrug","talk":True},{"id":"me","pos":[-0.9,2.2],"rot":40,"face":"sad","anim":"idle"}],
     cam={"pos":[0,2.0,7.0],"to":[0,1.9,6.4],"look":[0,1.3,2.0],"fov":58})
# 112 so nobody gets the chance to miss me.
shot(112,time="dusk",actors=[{"id":"me","pos":[2.4,-5.0],"rot":0,"face":"sad","anim":"sit","y":0.0}],props=[P("bench",2.4,0,-5.3)],
     cam={"on":"me","shot":"medium","angle":-15,"push":-1})
# 120 I told myself that was fine.
shot(120,time="dusk",actors=[{"id":"me","pos":[2.4,-5.0],"rot":0,"faceAt":[[0,"grin"],[0.9,"sad"]],"anim":"sit"}],props=[P("bench",2.4,0,-5.3)],
     cam={"on":"me","shot":"close","angle":10,"push":1})
# 126 Then last night, at midnight on New Year's,
shot(126,time="night",clock=11.98,clockTo=12,clockStart=0.4,clockDur=2.2,cam={"pos":[-21,11.5,0],"to":[-22.5,11.5,0],"look":[-30,11.5,0],"fov":40})
# 134 my bell started ringing.
shot(134,time="night",set="bedroom",props=[P("bed",0.8,0,-2.4,interior=True,color="#3a6ad0")],
     actors=[{"id":"me","pos":[0.8,-2.6],"y":0.62,"rot":0,"faceAt":[[0,"sleepy"],[0.7,"surprised"]],"anim":"lie"}],dings=DING(4,0.2),
     cam={"pos":[0.8,5.4,-1.6],"to":[0.8,5.2,-1.9],"look":[0.8,0.6,-3.9],"fov":46})
# 138 Loud.
shot(138,time="night",ring={"home":1},dings=DING(7),cam=dict(bcam("home",1.3,40,push=0.1),shake=1))
# 139 And it didn't stop.
shot(139,time="night",actors=[{"id":"me","pos":[-1.2,-4.6],"rot":0,"face":"shocked","anim":"facepalm"}],ring={"home":1},dings=DING(6),
     cam={"pos":[0.4,1.8,-1.6],"to":[0.2,1.8,-2.0],"look":[-1.6,1.8,-5.8],"fov":58})
# 143 So I checked.
shot(143,time="night",actors=[{"id":"me","pos":[-1.2,-4.6],"rot":0,"face":"worried","anim":"lookAround"}],ring={"home":0.8},dings=DING(5),
     cam={"on":"me","shot":"medium","angle":-20,"push":1})
# 146 Mom was asleep upstairs.
shot(146,time="night",set="bedroom",props=[P("bed",0.8,0,-2.4,interior=True,color="#8a4a6a")],
     actors=[{"id":"mom","pos":[0.8,-2.6],"y":0.62,"rot":0,"face":"sleepy","anim":"lie"}],
     cam={"pos":[0.8,5.4,-1.6],"to":[0.8,5.2,-1.9],"look":[0.8,0.6,-3.9],"fov":46})
# 150 My dog was snoring on my feet.
shot(150,time="night",set="bedroom",props=[P("bed",0.8,0,-2.4,interior=True,color="#3a6ad0")],
     actors=[{"id":"me","pos":[0.8,-2.6],"y":0.62,"rot":0,"face":"worried","anim":"lie"},{"id":"dog","pos":[0.8,-1.0],"y":0.9,"rot":90,"anim":"sit"}],
     cam={"pos":[0.8,5.2,0.2],"to":[0.8,5.0,-0.2],"look":[0.8,0.6,-2.3],"fov":58})
# 157 My best friend Tia
shot(157,time="night",windows={"tia":"on"},actors=[{"id":"tia","pos":[1.2,5.0],"rot":180,"face":"happy","anim":"idle"}],cam={"on":"tia","shot":"close","angle":15,"push":1})
# 161 waved at me from across the street.
shot(161,time="night",actors=[{"id":"tia","pos":[1.2,5.0],"rot":180,"face":"grin","anim":"wave"},{"id":"me","pos":[-3.0,-4.3],"rot":160,"face":"worried","anim":"idle"}],ring={"home":0.7},dings=DING(4),
     cam={"pos":[-1.4,2.1,-6.0],"to":[-1.4,2.0,-5.5],"look":[1.2,1.2,5.0],"fov":56})
# 168 Everyone I know was right here.
N=[{"id":"rose","pos":[7.9,-5.0],"rot":-20,"face":"surprised","anim":"idle"},{"id":"pike","pos":[-10.2,-4.8],"rot":20,"face":"surprised","anim":"shrug"},
   {"id":"nell","pos":[-7.8,5.0],"rot":160,"face":"surprised","anim":"idle"},{"id":"tia","pos":[1.2,5.0],"rot":180,"face":"happy","anim":"wave"},
   {"id":"mom","pos":[1.0,-4.6],"rot":0,"face":"sleepy","anim":"idle"},{"id":"me","pos":[-1.0,-3.6],"rot":0,"face":"worried","anim":"shrug"},{"id":"dog","pos":[-0.2,-2.8],"rot":0,"anim":"wag"}]
shot(168,time="night",actors=N,ring={"home":0.7},dings=DING(4),cam={"pos":[0,13,9],"to":[0,12,8],"look":[0,0,-0.6],"fov":58})
# 174 So who was missing me?
shot(174,time="night",actors=[{"id":"me","pos":[-1.0,-4.2],"rot":0,"face":"scared","anim":"nervous"}],ring={"home":0.7},dings=DING(4),cam={"on":"me","shot":"close","angle":15,"push":1})
# 179 That's when I heard a second bell.
shot(179,time="night",actors=[{"id":"me","pos":[-1.0,-4.2],"rot":0,"faceAt":[[0,"worried"],[0.6,"shocked"]],"anim":"idle","headTo":[33,-4]}],ring={"home":0.7,"old":0.7},dings=DING(4),
     cam={"pos":[1.6,1.5,-2.6],"to":[1.2,1.45,-2.9],"look":[-1.0,1.25,-4.2],"fov":52})
# 186 The old house at the end of the street.
shot(186,time="night",ring={"old":0.7},dings=DING(4),cam={"pos":[20,2.0,1.0],"to":[24,2.2,0.4],"look":[32,2.4,-6],"fov":56})
# 195 Nobody has lived there for twelve years.
shot(195,time="night",ring={"old":0.7},dings=DING(4),cam={"pos":[33,1.6,2.8],"to":[33,1.9,0.8],"look":[32.6,2.8,-7],"fov":58})
# 202 Its bell was ringing
shot(202,time="night",ring={"old":0.8},dings=DING(4),cam=bcam("old",1.9,42,push=0.4))
# 208 in the exact same rhythm as mine.
shot(208,time="night",ring={"home":0.8},dings=DING(4),cam=bcam("home",1.9,42,push=0.4))
# 213 And then,
shot(213,time="night",actors=[{"id":"me","pos":[20.5,-3.0],"rot":90,"face":"shocked","anim":"idle"},{"id":"dog","pos":[19.6,-3.9],"rot":90,"anim":"tilt"}],ring={"old":0.6},dings=DING(4),
     cam={"pos":[24.5,1.5,-0.2],"to":[24.2,1.4,-0.5],"look":[20.5,1.0,-2.8],"fov":56})
# 215 a light turned on in the window.
shot(215,time="night",windows={"old":{"mode":"goOn","at":0.5,"dur":0.5}},ring={"old":0.6},dings=DING(4,0,1.2),
     cam={"pos":[33.4,2.2,1.5],"to":[33.6,2.3,-1.0],"look":[34.4,2.3,-7],"fov":56})
story={"title":"Your Bell Rings When You're Missed 🔔","time":"day","tail":1.8,"cast":cast,"world":world,"shots":S}
json.dump(story,open(sys.argv[1] if len(sys.argv)>1 else "story.json","w"),indent=1,ensure_ascii=False)
print(len(S),"shots")
