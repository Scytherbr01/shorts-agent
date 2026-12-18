import json, sys
cast={
 "me":{"shirt":"#2fb0a8","pants":"#2b3a55","hair":"short","hairColor":"#6b3f1f","freckles":True,"scale":0.85},
 "tiny":{"shirt":"#2fb0a8","pants":"#2b3a55","hair":"short","hairColor":"#6b3f1f","freckles":True,"scale":0.6},
 "mom":{"skin":"#f2c79b","shirt":"#d9578a","pants":"#2b3a55","hair":"long","hairColor":"#6b3f1f","blush":True},
 "pell":{"skin":"#f6d5b5","shirt":"#8e6bbf","pants":"#3a2e26","hair":"bun","hairColor":"#e6e6e6","glasses":True,"blush":True,"scale":0.92},
 "leo":{"skin":"#8d5a3a","shirt":"#e0a63b","pants":"#2b3a55","hair":"short","hairColor":"#1d1a1a","scale":1.0},
 "otto":{"skin":"#e8b98f","shirt":"#46a35b","pants":"#3a2e26","hair":"spiky","hairColor":"#e05ac8","mustache":True,"vest":"#8a5a2b"},
 "quill":{"skin":"#f2c79b","shirt":"#4a3a6b","pants":"#222222","hair":"short","hairColor":"#d6d6d6","hat":"top","glasses":True,"vest":"#6b2a3a","mustache":True},
 "barber":{"skin":"#c68a5c","shirt":"#f2f2f2","pants":"#2b3a55","hair":"short","hairColor":"#2a1d14","apron":True,"mustache":True,"stripes":"#d94a4a"},
 "stranger":{"skin":"#bfc6d0","shirt":"#1d2230","pants":"#111111","hair":"none","hat":"top","glasses":True,"scale":1.08},
 "dog":{"kind":"dog"},
}
north=[("h1",-36),("h2",-27),("h3",-18),("h4",-9),("home",0),("barber",9),("h6",18),("h7",27),("h8",36)]
south=[("s1",-27),("s2",-18),("shop",-9),("s4",0),("s5",9),("s6",18),("s7",27)]
houses=[{"id":i,"x":x,"side":"n"} for i,x in north]+[{"id":i,"x":x,"side":"s"} for i,x in south]
for h in houses:
    if h["id"]=="home": h.update(color="#c98b52",roof="#3d4a5a",doorColor="#2f5d8a")
    if h["id"]=="shop": h.update(color="#6b5a8a",roof="#2e2440",sign="MEMORIES",awning="#7b4fc9",counter=True,doorColor="#c9a13b")
    if h["id"]=="barber": h.update(sign="BARBER",awning="#d94a4a",counter=True)
world={"houses":houses,"tower":[-47,0],"trees":[[-42,-11],[42,-11],[-40,11],[40,11]]}
S=[]
def shot(at, **k): k["at"]=at; S.append(k)
def P(t,x,y,z,**o): d={"type":t,"pos":[x,y,z],"interior":True}; d.update(o); return d
SHOP=dict(set="bedroom")
def shelves(**o):
    return [P("shelf",0,0,-4.35,seed=3,**o), P("shelf",-5.4,0,-1.2,rot=90,seed=9,**o), P("shelf",5.4,0,-0.6,rot=-90,seed=11,**o), P("counter",0,0,-1.4)]
MYJAR=lambda **o: P("jar",0.5,3.06,-4.25,color="#ffd36b",label=True,pulse=True,**o)
RECEIPT=P("note",-0.2,3.07,-4.1,rot=15)
QUILL={"id":"quill","pos":[0,-2.5],"rot":0}

# 0 In this world,
shot(0, time="dusk", lanterns={"*":"on"}, cam={"pos":[-2,6,-3],"to":[-5,4,-1.5],"look":[-9,2.2,6],"fov":52})
# 3 you can sell your memories.
shot(3, **SHOP, time="dusk", props=shelves(), actors=[dict(QUILL,face="grin",anim="offer",hold={"type":"jar","color":"#7fd6ff"},talk=False)],
     cam={"pos":[0.4,2.4,2.4],"to":[0.3,2.4,1.6],"look":[0,1.9,-2.5],"fov":52})
# 8 They float out of your head as little glowing lights,
shot(8, time="day", actors=[{"id":"leo","pos":[0,-4.6],"rot":0,"face":"surprised","headUp":20}],
     props=[{"type":"orb","pos":[0,2.6,-4.6],"to":[0,3.7,-4.6],"color":"#9dff8a","ease":True}],
     cam={"pos":[0.6,2.6,-0.9],"to":[0.5,2.8,-1.4],"look":[0,2.6,-4.6],"lookTo":[0,3.0,-4.6],"fov":52})
# 18 and they go into glass jars.
shot(18, **SHOP, time="dusk", props=shelves()+[P("jar",0.2,1.18,-1.2,color="#9dff8a",glow=0.1,glowTo=1,glowStart=0.5,glowDur=0.4),
     P("orb",-0.6,2.8,0.8,to=[0.2,1.38,-1.2],color="#9dff8a",moveDur=0.7)],
     actors=[dict(QUILL,face="happy",anim="idle")],
     cam={"pos":[1.4,2.2,1.4],"to":[1.2,2.0,0.9],"look":[0.2,1.4,-1.2],"fov":50})
# 24 Granny Pell sold the day her cat ran away,
shot(24, **SHOP, time="dusk", props=shelves(), actors=[dict(QUILL,face="neutral",anim="hold",hold={"type":"jar","color":"#7fd6ff","glow":0.1,"glowTo":1,"glowStart":0.8}),
     {"id":"pell","pos":[0.2,-0.2],"rot":180,"faceAt":[[0,"sad"],[1.0,"neutral"]]}],
     cam={"pos":[-2.4,2.2,-3.4],"to":[-2.2,2.2,-3.1],"look":[0,1.6,-0.4],"fov":55})
# 33 and now she's happy all the time.
shot(33, time="day", actors=[{"id":"pell","pos":[0,-4.6],"rot":0,"face":"grin","anim":"wave","talk":False}],
     cam={"on":"pell","shot":"close","angle":12,"push":1})
# 40 Big Leo sold every math test he ever failed.
shot(40, **SHOP, time="dusk", props=shelves()+[P("note",-0.6,1.2,-1.3,rot=10),P("note",-0.3,1.22,-1.2,rot=-20),P("note",0.1,1.24,-1.35,rot=35),
     P("jar",0.8,1.18,-1.3,color="#ff8fc8",glow=0.2,glowTo=1,glowStart=1.2)],
     actors=[{"id":"leo","pos":[0,-0.2],"rot":180,"face":"grin","anim":"shrug"},dict(QUILL,face="suspicious",anim="idle")],
     cam={"pos":[-2.4,2.3,-3.6],"to":[-2.2,2.3,-3.3],"look":[0,1.6,-0.4],"fov":55})
# 49 Grandpa Otto sold his worst haircut
shot(49, time="day", actors=[{"id":"otto","pos":[9,5.0],"rot":180,"faceAt":[[0,"worried"],[0.9,"sad"]],"anim":"facepalm"}],
     cam={"on":"otto","shot":"close","angle":10,"push":1})
# 55 for a brand new bike.
shot(55, time="day", props=[{"type":"bike","pos":[-6,0,0.8],"to":[3,0,0.8],"rot":90,"ease":False,"color":"#e23b3b"}],
     actors=[{"id":"otto","pos":[-6,0.8],"y":0.52,"walkTo":[3,0.8],"walkEase":False,"anim":"sit","face":"grin","hairColor":"#d6d6d6"}],
     cam={"pos":[5,2.0,3.4],"to":[4.5,2.0,3.0],"look":[-5,1.4,0.8],"lookTo":[2.2,1.4,0.8],"fov":52})
# 60 All the jars end up on the shelves
shot(60, **SHOP, time="dusk", props=shelves(pulse=True), cam={"pos":[-3.4,2.0,1.6],"to":[3.2,2.4,1.6],"look":[-1.2,1.8,-4.3],"lookTo":[1.0,1.8,-4.3],"fov":55})
# 69 at Quill's Memory Shop.
shot(69, time="dusk", lanterns={"*":"on"}, actors=[{"id":"quill","pos":[-8.4,4.6],"rot":180,"face":"smug","anim":"wave"}],
     props=[{"type":"jar","pos":[-11.2,0,4.6],"color":"#ffd36b"},{"type":"jar","pos":[-6.6,0,4.6],"color":"#7fd6ff"}],
     cam={"pos":[-8.6,2.6,-3.0],"to":[-8.6,2.5,-1.6],"look":[-8.8,2.6,6],"fov":55})
# 72 There's only one rule.
shot(72, **SHOP, time="dusk", props=shelves(), actors=[dict(QUILL,face="suspicious",anim="pointUp")], cam={"on":"quill","shot":"close","angle":0,"push":1})
# 76 Once you sell a memory,
shot(76, **SHOP, time="dusk", props=shelves()+[P("jar",0.3,1.18,-1.2,color="#c49bff")],
     actors=[{"id":"pell","pos":[0.3,-0.1],"rot":180,"face":"happy","anim":"idle"},dict(QUILL,face="neutral",anim="idle")],
     cam={"pos":[2.4,2.1,-3.5],"to":[2.2,2.1,-3.2],"look":[0.2,1.4,-0.6],"fov":52})
# 81 you can never buy it back.
shot(81, **SHOP, time="dusk", props=shelves()+[P("jar",0.6,1.18,-1.2,color="#c49bff")], actors=[dict(QUILL,face="angry",anim="shake")],
     cam={"on":"quill","shot":"medium","angle":-12,"push":1})
# 87 Here's the weird part.
shot(87, time="dusk", lanterns={"*":"on"}, cam={"pos":[6,2.4,-2],"to":[-6,2.4,-2],"look":[6,2.6,7],"lookTo":[-6,2.6,7],"fov":50})
# 91 When a memory leaves your head,
shot(91, time="day", props=[{"type":"orb","pos":[9,3.0,5.0],"to":[9,5.5,5.6],"color":"#c49bff"}],
     actors=[{"id":"otto","pos":[9,5.0],"rot":180,"faceAt":[[0,"surprised"],[1.0,"happy"]],"headUp":15,"hairTo":"#d6d6d6","hairStart":0.6}],
     cam={"on":"otto","shot":"medium","angle":-10,"push":-1})
# 97 it disappears from everyone else's head too.
shot(97, time="day", crowd={"n":10,"center":[0,0],"spread":[5,1.6],"faces":["neutral","suspicious","surprised"],"anims":["shrug","lookAround","think"],"seed":21,"look":"cam"},
     props=[{"type":"orb","pos":[x,2.8,z],"to":[x,9,z],"color":c,"r":0.1,"moveStart":d} for x,z,c,d in [(-3,0,"#c49bff",0),(-1,-1,"#c49bff",0.3),(1.2,0.5,"#c49bff",0.15),(3,-0.6,"#c49bff",0.45),(0,1.2,"#c49bff",0.6)]],
     cam={"pos":[0,5.6,6.6],"to":[0,5.8,6.2],"look":[0,1.6,-0.5],"lookTo":[0,2.6,-0.5],"fov":55})
# 104 Nobody remembers Grandpa's haircut.
shot(104, time="day", actors=[{"id":"otto","pos":[0,0],"rot":0,"face":"grin","anim":"hips","hairColor":"#d6d6d6"},{"id":"pell","pos":[-1.6,0.6],"rot":25,"face":"suspicious","anim":"shrug"},{"id":"leo","pos":[1.6,0.6],"rot":-25,"face":"neutral","anim":"think"}],
     cam={"pos":[0,2.2,5.6],"to":[0,2.1,4.8],"look":[0,1.6,0.2],"fov":55})
# 108 Not even the barber.
shot(108, time="day", actors=[{"id":"barber","pos":[8.4,-4.6],"rot":0,"face":"suspicious","anim":"shrug","talk":False}], cam={"on":"barber","shot":"medium","angle":15,"push":1})
# 112 Me?
shot(112, time="dusk", lanterns={"*":"on"}, actors=[{"id":"me","pos":[-9,3.8],"rot":180,"face":"happy","anim":"wave"}], cam={"on":"me","shot":"close","angle":0,"push":1})
# 113 I went in to sell the time
shot(113, **SHOP, time="dusk", props=shelves(), actors=[{"id":"me","pos":[-0.8,3.2],"walkTo":[-0.3,0.0],"walkDur":1.3,"face":"happy","endRot":180},dict(QUILL,face="happy",anim="wave")],
     cam={"pos":[3.4,2.4,-1.4],"to":[3.2,2.4,-1.2],"look":[-0.5,1.3,1.2],"fov":55})
# 120 I fell off the stage at the school play.
shot(120, time="day", props=[{"type":"counter","pos":[0,0,-4.2],"w":6,"color":"#8a5a8a"}],
     actors=[{"id":"me","pos":[0.4,-4.0],"y":1.18,"rot":0,"face":"shocked","anim":"scared"}],
     crowd={"n":10,"center":[0,0.8],"spread":[4.5,1.0],"faces":["grin","happy"],"anims":["point","cheer","idle"],"seed":4,"look":[0,-4]},
     cam={"pos":[5.2,2.8,-1.2],"to":[4.8,2.7,-1.3],"look":[0.2,1.8,-3.4],"fov":58})
# 129 But on the top shelf,
shot(129, **SHOP, time="dusk", props=shelves()+[MYJAR()], cam={"pos":[0.3,1.4,-1.2],"to":[0.3,1.6,-1.6],"look":[0.2,1.4,-4.3],"lookTo":[0.4,3.2,-4.3],"fov":52})
# 135 I saw a jar with my name on it.
shot(135, **SHOP, time="dusk", props=shelves()+[MYJAR()], actors=[{"id":"me","pos":[-0.3,-2.9],"rot":180,"face":"surprised","headUp":30}],
     cam={"pos":[0.5,3.5,-2.0],"to":[0.5,3.4,-2.5],"look":[0.5,3.2,-4.3],"fov":50})
# 143 Inside, a tiny version of me was blowing out birthday candles.
shot(143, set="bedroom", time="night", window="#f5d36b", props=[P("crate",0.3,0,0.4),P("cake",0.3,0.9,0.4)],
     actors=[{"id":"tiny","pos":[0.3,-0.5],"rot":0,"face":"grin","anim":"lean"},{"id":"mom","pos":[-1.5,-0.2],"rot":40,"face":"happy","anim":"cheer"}],
     cam={"pos":[-0.6,2.0,4.0],"to":[-0.6,1.9,3.4],"look":[-0.6,1.2,-0.2],"fov":58})
# 154 And next to the jar was a receipt.
shot(154, **SHOP, time="dusk", props=shelves()+[MYJAR(),RECEIPT], cam={"pos":[0.1,3.9,-3.1],"to":[0.1,3.8,-3.4],"look":[0.1,3.1,-4.2],"fov":50})
# 162 It said, "Sold by Mom."
shot(162, **SHOP, time="dusk", props=shelves()+[MYJAR()], actors=[{"id":"me","pos":[-0.3,-3.0],"rot":0,"faceAt":[[0,"surprised"],[0.6,"shocked"]],"anim":"hold","hold":"note"}],
     cam={"on":"me","shot":"close","angle":0,"push":1,"shake":2})
# 167 That night, I asked her why.
shot(167, set="kitchen", time="night", actors=[{"id":"me","pos":[-0.7,2.0],"rot":55,"face":"sad","anim":"hold","hold":"note","talk":True},{"id":"mom","pos":[0.7,2.2],"rot":-55,"face":"neutral"}],
     cam={"pos":[0.2,2.1,6.2],"to":[0.2,2.1,5.7],"look":[0.1,1.6,2.1],"fov":58})
# 173 She looked at me, smiled,
shot(173, set="kitchen", time="night", actors=[{"id":"mom","pos":[0.7,2.2],"rot":-55,"faceAt":[[0,"neutral"],[0.5,"happy"]]}], cam={"on":"mom","shot":"close","angle":-20,"push":1})
# 180 and said, "What jar?"
shot(180, set="kitchen", time="night", actors=[{"id":"mom","pos":[0.7,2.2],"rot":-55,"face":"happy","anim":"shrug","talk":True}], cam={"on":"mom","shot":"extreme","angle":-10,"push":1})
# 182 She doesn't remember.
shot(182, set="kitchen", time="night", actors=[{"id":"me","pos":[-0.7,2.0],"rot":55,"face":"sad","anim":"idle"}], cam={"on":"me","shot":"close","angle":10,"push":1})
# 185 Nobody does.
shot(185, **SHOP, time="night", props=shelves()+[MYJAR()], cam={"pos":[0,2.4,4.2],"to":[0,2.6,2.6],"look":[0,2.0,-4],"lookTo":[0.3,2.8,-4.3],"fov":55})
# 187 So tomorrow, I'm going back to that shop
shot(187, set="bedroom", time="night", props=[P("bed",0.6,0,-2.6),P("coinPile",-2.6,0,1.4,size=1.2)],
     actors=[{"id":"me","pos":[-1.2,1.6],"rot":0,"face":"smug","anim":"hold","hold":"coin"}],
     cam={"pos":[-0.8,2.2,5.4],"to":[-0.9,2.0,4.6],"look":[-1.1,1.0,0.6],"fov":52})
# 195 with every coin I have.
shot(195, time="dawn", lanterns={"*":"on"}, props=[{"type":"coinPile","pos":[-9.8,0,3.6],"size":1.0}],
     actors=[{"id":"me","pos":[-8.6,3.8],"rot":180,"face":"grin","anim":"holdBoth","hold":"coin","holdL":"coin"}], cam={"on":"me","shot":"medium","angle":10,"push":1})
# 200 Because old Quill just told me something.
shot(200, **SHOP, time="dusk", props=shelves(), actors=[{"id":"quill","pos":[0,-2.0],"rot":0,"face":"suspicious","anim":"lean","talk":True}], cam={"on":"quill","shot":"close","angle":15,"push":1})
# 207 Someone else is coming
shot(207, time="night", lanterns={"*":"flicker"}, actors=[{"id":"stranger","pos":[-2,-2],"walkTo":[-5.6,2.2],"walkDur":2.2,"face":"smug"}],
     cam={"pos":[-8.5,1.8,4.6],"to":[-8.3,1.8,4.4],"look":[-3.5,1.9,-0.8],"lookTo":[-5,2.0,1.2],"fov":55})
# 211 to buy it first.
shot(211, **SHOP, time="night", props=shelves()+[MYJAR()], actors=[{"id":"me","pos":[-0.3,0.4],"rot":180,"faceAt":[[0,"surprised"],[0.4,"shocked"]],"anim":"scared"}],
     cam={"on":"me","shot":"extreme","angle":0,"push":1,"shake":2})
story={"title":"The Memory Shop 🧠","time":"dusk","tail":1.6,"cast":cast,"world":world,"shots":S}
json.dump(story,open(sys.argv[1] if len(sys.argv)>1 else "story.json","w"),indent=1,ensure_ascii=False)
print(len(S),"shots")
