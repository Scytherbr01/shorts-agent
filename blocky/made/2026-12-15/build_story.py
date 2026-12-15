import json, sys
GRAY="#d6d6d6"; BROWN="#6b3f1f"
cast={
 "me":{"shirt":"#2fb0a8","pants":"#2b3a55","hair":"short","hairColor":BROWN,"freckles":True,"scale":0.85},
 "theo":{"shirt":"#f2c230","pants":"#3a2e26","hair":"spiky","hairColor":BROWN,"skin":"#f2c79b","freckles":True,"scale":0.66},
 "grump":{"skin":"#e0ac7e","shirt":"#d94a4a","pants":"#3a2e26","hair":"short","hairColor":"#2a1d14","mustache":True},
 "nana":{"skin":"#f2c79b","shirt":"#c46a9a","pants":"#5a4a6a","hair":"bun","hairColor":GRAY,"glasses":True,"scale":0.92},
 "delgado":{"skin":"#c68a5c","shirt":"#8e5bd0","pants":"#2b3a55","hair":"long","hairColor":"#1d1a1a","blush":True},
 "oldman":{"skin":"#f2c79b","shirt":"#7a5a3a","vest":"#3d4a5a","pants":"#444","hair":"short","hairColor":GRAY,"glasses":True,"mustache":True,"scale":0.95},
 "twinA":{"skin":"#e0ac7e","shirt":"#3b8be0","pants":"#2b3a55","hair":"short","hairColor":GRAY,"scale":0.8,"glasses":True},
 "twinB":{"skin":"#e0ac7e","shirt":"#e07a3b","pants":"#2b3a55","hair":"short","hairColor":GRAY,"scale":0.8,"glasses":True},
 "grandpa":{"skin":"#e0ac7e","shirt":"#46a35b","pants":"#3a2e26","hair":"spiky","hairColor":"#4a3020","glasses":True,"mustache":True},
 "sadkid":{"skin":"#8d5a3a","shirt":"#8e5bd0","pants":"#2b3a55","hair":"pigtails","hairColor":"#1d1a1a","scale":0.8},
 "scaredguy":{"skin":"#f2c79b","shirt":"#46a35b","pants":"#2b3a55","hair":"curly","hairColor":"#c0642a"},
 "sleepy":{"skin":"#c68a5c","shirt":"#3b8be0","pants":"#444","hair":"short","hairColor":"#1d1a1a","hat":"cap","hatColor":"#2f5d8a"},
 "mom":{"skin":"#f2c79b","shirt":"#d94a4a","pants":"#2b3a55","hair":"long","hairColor":GRAY},
 "dad":{"skin":"#f2c79b","shirt":"#2f5d8a","pants":"#3a2e26","hair":"short","hairColor":GRAY,"mustache":True},
 "grandma":{"skin":"#f2c79b","shirt":"#46a35b","pants":"#5a4a6a","hair":"bun","hairColor":GRAY,"glasses":True,"scale":0.9},
}
north=[("h1",-36),("h2",-27),("h3",-18),("h4",-9),("home",0),("h5",9),("h6",18),("h7",27),("h8",36)]
south=[("s1",-27),("s2",-18),("s3",-9),("s4",0),("s5",9),("s6",18),("s7",27)]
houses=[{"id":i,"x":x,"side":"n"} for i,x in north]+[{"id":i,"x":x,"side":"s"} for i,x in south]
for h in houses:
    if h["id"]=="home": h.update(color="#c98b52",roof="#3d4a5a",doorColor="#2f5d8a")
    if h["id"]=="s3": h.update(sign="BAKERY",awning="#c0392b",counter=True)
world={"houses":houses,"tower":[-47,0],"trees":[[-42,-11],[42,-11],[-40,11],[40,11]]}
S=[]
def shot(at, **k): k["at"]=at; S.append(k)
K=dict(set="kitchen",time="night")
CAKE={"type":"cake","pos":[0.6,1.62,0.1],"interior":True,"candle":False}
# 0 In this world, every time you get angry,
shot(0, time="day", actors=[{"id":"grump","pos":[0,-4.8],"rot":0,"face":"angry","anim":"shake","steam":True}], cam={"on":"grump","shot":"medium","angle":12,"push":1})
# 8 your hair turns gray.
shot(8, time="day", actors=[{"id":"grump","pos":[0,-4.8],"rot":0,"face":"angry","anim":"hips","steam":True,"hairTo":GRAY,"hairStart":0.2,"hairDur":0.9}], cam={"on":"grump","shot":"close","angle":-10,"push":1})
# 12 And everyone standing near you
shot(12, time="day", actors=[{"id":"grump","pos":[0,-2.6],"rot":0,"face":"angry","anim":"cross","steam":True,"hairColor":GRAY}],
     crowd={"n":8,"center":[0,-4.6],"spread":[4.5,0.4],"faces":["worried","surprised"],"anims":["idle","nervous"],"seed":5,"look":[0,-2.6]},
     cam={"pos":[3.5,3.4,5.5],"to":[3.0,3.1,4.8],"look":[0,1.4,-3.2],"fov":52})
# 16 gets a little bit younger.
shot(16, time="day", actors=[{"id":"nana","pos":[1.0,-3.4],"rot":0,"face":"grin","anim":"jump","hairTo":"#5a3a22","hairStart":0.1,"hairDur":0.8},{"id":"grump","pos":[-1.2,-4.4],"rot":20,"face":"angry","steam":True,"hairColor":GRAY}],
     cam={"on":"nana","shot":"medium","angle":-15,"push":1})
# 22 Mrs. Delgado yelled at a parking meter once.
shot(22, time="day", actors=[{"id":"delgado","pos":[-1.0,1.8],"rot":90,"face":"angry","anim":"point","steam":True,"talk":True}],
     props=[{"type":"meter","pos":[0.6,0,1.8],"rot":-90}],
     cam={"pos":[-0.3,2.2,6.0],"to":[-0.3,2.1,5.4],"look":[-0.3,1.8,1.8],"fov":55})
# 30 Her hair went silver,
shot(30, time="day", actors=[{"id":"delgado","pos":[-1.0,1.8],"rot":20,"face":"shocked","anim":"shrug","hairTo":"#e0e0e8","hairStart":0.1,"hairDur":0.7}], cam={"on":"delgado","shot":"close","angle":0,"push":1})
# 34 and the old man next to her started skipping.
shot(34, time="day", actors=[{"id":"oldman","pos":[-2.0,-3.4],"walkTo":[1.4,-1.0],"walkEase":False,"anim":"jump","face":"grin","hairTo":"#3a2a1a","hairDur":0.8},{"id":"delgado","pos":[-2.0,-4.4],"rot":20,"face":"sad","hairColor":"#e0e0e8"}],
     cam={"pos":[0.2,2.0,4.6],"to":[0.8,2.0,4.4],"look":[-1.4,1.5,-2.8],"lookTo":[1.0,1.5,-1.2],"fov":55})
# 43 The Fischer twins fight
shot(43, **K, actors=[{"id":"twinA","pos":[-0.9,2.0],"rot":70,"face":"angry","anim":"hold","hold":"remote","steam":True,"hairColor":"#7a4a22"},{"id":"twinB","pos":[0.6,2.0],"rot":-70,"face":"angry","anim":"point","steam":True,"hairColor":"#7a4a22"}],
     cam={"pos":[-0.2,2.0,6.6],"to":[-0.2,1.9,5.8],"look":[-0.15,1.6,2.0],"fov":48})
# 50 over the TV remote every single night.
shot(50, **K, actors=[{"id":"twinA","pos":[-0.7,2.0],"rot":70,"face":"angry","anim":"hold","hold":"remote","steam":True,"hairColor":"#7a4a22","hairTo":GRAY,"hairStart":0.4,"hairDur":1.0},{"id":"twinB","pos":[0.5,2.0],"rot":-70,"face":"angry","anim":"hold","steam":True,"hairColor":"#7a4a22","hairTo":GRAY,"hairStart":0.4,"hairDur":1.0}],
     cam={"pos":[-0.1,1.8,5.4],"to":[-0.1,1.8,5.0],"look":[-0.1,1.5,2.0],"fov":50})
# 54 They're eleven,
shot(54, time="day", actors=[{"id":"twinA","pos":[-0.7,-4.6],"rot":0,"face":"sad","anim":"idle"},{"id":"twinB","pos":[0.7,-4.6],"rot":0,"face":"sad","anim":"idle"}],
     cam={"pos":[0,1.7,0.2],"to":[0,1.6,-0.6],"look":[0,1.5,-4.6],"fov":50})
# 56 and they both look like grandpas.
shot(56, time="day", actors=[{"id":"twinA","pos":[-0.6,-4.6],"rot":0,"face":"worried","anim":"shrug"},{"id":"twinB","pos":[0.6,-4.6],"rot":0,"face":"sad","anim":"facepalm"}],
     cam={"pos":[0,1.9,-0.6],"to":[0,1.9,-1.1],"look":[0,1.7,-4.6],"fov":50})
# 62 Meanwhile, their real grandpa
shot(62, time="day", actors=[{"id":"grandpa","pos":[2.0,-1.8],"rot":0,"face":"grin","anim":"wave"}], props=[{"type":"bike","pos":[3.2,0,-1.6],"rot":90}], cam={"on":"grandpa","shot":"medium","angle":20,"push":1})
# 66 just learned to ride a bike.
shot(66, time="day", actors=[{"id":"grandpa","pos":[-5,0.8],"walkTo":[3,0.8],"walkEase":False,"anim":"sit","y":0.52,"face":"grin"}],
     props=[{"type":"bike","pos":[-5,0,0.8],"to":[3,0,0.8],"rot":90,"ease":False}],
     crowd={"n":5,"center":[-1,-3.2],"spread":[4,0.4],"faces":["happy","surprised"],"anims":["cheer","idle"],"seed":8,"look":[0,0.8]},
     cam={"pos":[-4,1.9,6.5],"to":[1.5,1.9,6.5],"look":[-4.2,1.3,0.8],"lookTo":[2.2,1.3,0.8],"fov":50})
# 72 There's only one rule.
shot(72, time="dusk", crowd={"n":12,"center":[0,0],"spread":[10,3.5],"faces":["happy","neutral"],"anims":["idle","lookAround","wave"],"seed":11,"look":[0,0]},
     cam={"pos":[-24,10,1],"to":[-18,8,1],"look":[0,0,0],"lookTo":[4,0,0],"fov":50})
# 76 Keep your cool.
shot(76, time="dusk", crowd={"n":9,"center":[0,-1.8],"spread":[4.2,0.4],"faces":["happy","sleepy","neutral"],"anims":["nod","think","idle"],"seed":13,"look":"cam"},
     cam={"pos":[0,1.7,4.4],"to":[0,1.6,3.8],"look":[0,1.5,-1.8],"fov":55})
# 79 Here's the weird part.
shot(79, time="night", cam={"pos":[3,6,5],"to":[1,5,4],"look":[-4,0,-3],"lookTo":[-6,0,-3],"fov":50})
# 83 Nobody ever turns gray from being sad,
shot(83, time="day", actors=[{"id":"sadkid","pos":[9,-4.8],"rot":0,"face":"sad","anim":"holdBoth"}], cam={"on":"sadkid","shot":"medium","angle":10,"push":1})
# 90 or scared,
shot(90, time="night", actors=[{"id":"scaredguy","pos":[-9,-4.8],"rot":0,"face":"scared","anim":"scared"}], cam={"on":"scaredguy","shot":"close","angle":-10,"push":1,"shake":2})
# 92 or tired.
shot(92, time="dawn", actors=[{"id":"sleepy","pos":[18,-4.8],"rot":0,"face":"sleepy","anim":"lean"}], cam={"on":"sleepy","shot":"medium","angle":15,"push":1})
# 94 Only angry.
shot(94, time="day", crowd={"n":8,"center":[0,-1.8],"spread":[3.6,0.3],"faces":["angry"],"anims":["shake","cross","hips"],"seed":15,"look":"cam"},
     actors=[{"id":"grump","pos":[0,0.2],"rot":0,"face":"angry","anim":"hips","steam":True,"hairColor":GRAY}],
     cam={"pos":[0,2.0,5.2],"to":[0,1.9,4.4],"look":[0,1.6,-0.8],"fov":55,"shake":2})
# 96 Me?
shot(96, time="day", actors=[{"id":"me","pos":[-1.2,-5.0],"rot":0,"face":"happy","anim":"wave","talk":True}], cam={"on":"me","shot":"close","angle":10,"push":1})
# 97 I've never been angry in my whole life.
shot(97, time="day", actors=[{"id":"me","pos":[2,-2.0],"rot":10,"face":"smug","anim":"nod","talk":True}], crowd={"n":4,"center":[2,3.5],"spread":[4,0.4],"faces":["angry"],"anims":["shake"],"seed":19,"look":[2,-2]},
     cam={"on":"me","shot":"full","angle":-20,"push":1})
# 105 My hair is perfectly brown.
shot(105, time="day", actors=[{"id":"me","pos":[2,-2.0],"rot":0,"face":"grin","anim":"pointUp"}], cam={"on":"me","shot":"close","angle":25,"rise":0.8,"push":1})
# 110 Then my little brother Theo
shot(110, **K, actors=[{"id":"theo","pos":[-0.8,1.5],"rot":15,"face":"smug","anim":"wave"}], props=[CAKE], cam={"on":"theo","shot":"medium","angle":5,"push":1})
# 115 ate the last slice of my birthday cake.
shot(115, **K, actors=[{"id":"theo","pos":[-0.8,1.5],"rot":10,"face":"grin","anim":"hold","hold":"slice","crumbs":True,"talk":False}], props=[CAKE,{"type":"crumbs","pos":[0.2,1.65,0.6],"interior":True}],
     cam={"pos":[-0.1,1.9,4.8],"to":[-0.2,1.8,4.2],"look":[-0.4,1.4,1.2],"fov":50})
# 123 I felt my face get hot.
shot(123, **K, actors=[{"id":"me","pos":[0.9,1.6],"rot":-20,"faceAt":[[0,"suspicious"],[0.7,"angry"]],"anim":"hips"}], cam={"on":"me","shot":"close","angle":-5,"push":1})
# 129 Steam came out of my ears.
shot(129, **K, actors=[{"id":"me","pos":[0.9,1.6],"rot":-20,"face":"angry","anim":"shake","steam":True}], cam={"on":"me","shot":"close","angle":20,"push":-1,"shake":2})
# 135 And my hair went gray,
shot(135, **K, actors=[{"id":"me","pos":[0.9,1.6],"rot":-10,"faceAt":[[0,"angry"],[1.0,"shocked"]],"anim":"idle","steam":True,"hairTo":GRAY,"hairStart":0.2,"hairDur":0.9}], cam={"on":"me","shot":"close","angle":0,"rise":0.5,"push":1})
# 140 right there at the table.
shot(140, **K, actors=[{"id":"me","pos":[0.9,1.6],"rot":-30,"face":"shocked","anim":"scared","hairColor":GRAY},{"id":"theo","pos":[-0.9,1.5],"rot":30,"face":"smug","anim":"hold","hold":"slice"}], props=[CAKE],
     cam={"pos":[0,2.6,6.8],"to":[0,2.4,6.2],"look":[0,1.4,1.2],"fov":50})
# 145 But Theo didn't get younger.
shot(145, **K, actors=[{"id":"theo","pos":[-0.9,1.5],"rot":20,"face":"smug","anim":"cross"}], cam={"on":"theo","shot":"medium","angle":0,"push":1})
# 150 He got older.
shot(150, **K, actors=[{"id":"theo","pos":[-0.9,1.5],"rot":20,"faceAt":[[0,"smug"],[0.5,"grin"]],"anim":"hips","scaleTo":0.8,"scaleDur":1.2}], cam={"on":"theo","shot":"medium","angle":0,"push":-1})
# 153 He grew taller than me, right in front of my eyes.
shot(153, **K, actors=[{"id":"theo","pos":[-0.8,1.7],"rot":60,"face":"grin","anim":"hips","scale":0.8,"scaleTo":1.12,"scaleStart":0.2,"scaleDur":2.0},{"id":"me","pos":[0.8,1.8],"rot":-60,"face":"shocked","anim":"scared","hairColor":GRAY}],
     cam={"pos":[0,1.8,6.6],"to":[0,2.4,6.2],"look":[0,1.6,1.7],"lookTo":[0,2.2,1.7],"fov":52})
# 164 He wiped his mouth and smiled.
shot(164, **K, actors=[{"id":"theo","pos":[-0.8,1.7],"rot":25,"scale":1.12,"faceAt":[[0,"neutral"],[0.9,"smug"]],"anim":"think"}], cam={"pos":[-0.6,3.2,5.4],"to":[-0.6,3.2,4.9],"look":[-0.8,2.9,1.7],"fov":48})
# 170 Then he leaned in and whispered,
shot(170, **K, actors=[{"id":"theo","pos":[-0.3,1.8],"rot":75,"scale":1.12,"face":"smug","anim":"lean"},{"id":"me","pos":[0.9,1.8],"rot":-60,"face":"scared","anim":"nervous","hairColor":GRAY}],
     cam={"pos":[1.4,2.4,5.6],"to":[1.2,2.3,5.0],"look":[0.4,2.0,1.8],"fov":48})
# 176 you're not the first one I've done this to.
shot(176, **K, actors=[{"id":"theo","pos":[-0.3,1.8],"rot":30,"scale":1.12,"face":"smug","anim":"idle","talk":True}], cam={"pos":[-0.2,3.1,5.0],"to":[-0.2,3.1,4.6],"look":[-0.3,2.9,1.8],"fov":42})
# 185 Behind him, the whole family was standing in the doorway.
FAM=[{"id":"mom","pos":[-4.6,-1.8],"rot":90,"face":"neutral"},{"id":"dad","pos":[-4.6,-0.5],"rot":90,"face":"neutral"},{"id":"grandma","pos":[-4.4,0.8],"rot":90,"face":"neutral"}]
DOOR={"type":"door","pos":[-5.8,0,-0.5],"rot":90,"interior":True}
shot(185, **K, actors=[{"id":"theo","pos":[-1.4,3.3],"rot":120,"scale":1.12,"face":"smug","anim":"cross"}]+FAM, props=[DOOR],
     cam={"pos":[2.8,2.5,4.8],"to":[2.4,2.5,4.3],"look":[-3.2,1.9,0.2],"fov":52})
# 195 Every single one of them was gray.
shot(195, **K, actors=[dict(f,face="smug" if f["id"]!="grandma" else "suspicious") for f in FAM], props=[DOOR],
     cam={"pos":[1.2,2.3,-0.5],"to":[-0.6,2.3,-0.5],"look":[-4.5,2.1,-0.5],"fov":50})
story={"title":"Your Temper Steals Your Years 👴","time":"day","tail":1.6,"cast":cast,"world":world,"shots":S}
json.dump(story,open(sys.argv[1] if len(sys.argv)>1 else "story.json","w"),indent=1,ensure_ascii=False)
print(len(S),"shots")
