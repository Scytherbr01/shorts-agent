import json, sys, math
cast={
 "me":{"shirt":"#3b8be0","pants":"#2b3a55","hair":"curly","hairColor":"#3b2a1a","skin":"#c68a5c","freckles":False,"scale":0.85},
 "dog":{"kind":"dog","fur":"#d9b26a","spot":"#8a5a2b"},
 "okafor":{"skin":"#8d5a3a","shirt":"#2f5d8a","pants":"#2b3a55","hat":"cap","hatColor":"#2f5d8a","hair":"short","hairColor":"#1d1a1a","mustache":True},
 "pearl":{"skin":"#f2c79b","shirt":"#c46a9a","pants":"#5a4a6a","hair":"bun","hairColor":"#d8d8d8","glasses":True,"scale":0.95},
 "pearl2":{"skin":"#f2c79b","shirt":"#46a35b","pants":"#3a4a3a","hair":"bun","hairColor":"#d8d8d8","glasses":True,"scale":0.95},
 "kidA":{"shirt":"#e07a3b","pants":"#3a2e26","hair":"spiky","hairColor":"#7a4a22","scale":0.8},
 "kidB":{"skin":"#e0ac7e","shirt":"#8e5bd0","pants":"#2b3a55","hair":"pigtails","hairColor":"#1d1a1a","scale":0.8,"blush":True},
 "neighbor":{"skin":"#e0ac7e","shirt":"#d94a4a","pants":"#3a2e26","hair":"short","hairColor":"#5a2a12"},
}
north=[("h1",-36),("h2",-27),("h3",-18),("pearlH",-9),("home",0),("h5",9),("h6",18),("h7",27),("h8",36)]
south=[("s1",-27),("s2",-18),("pearl2H",-9),("s3",0),("s4",9),("s5",18),("s6",27)]
houses=[{"id":i,"x":x,"side":"n"} for i,x in north]+[{"id":i,"x":x,"side":"s"} for i,x in south]
for h in houses:
    if h["id"]=="home": h.update(color="#c98b52",roof="#3d4a5a",doorColor="#2f5d8a")
    if h["id"]=="pearlH": h.update(color="#d6c3a0",roof="#7a3a2a",doorColor="#c46a9a")
    if h["id"]=="pearl2H": h.update(color="#d6c3a0",roof="#7a3a2a",doorColor="#46a35b")
circle=[[round(5.6*math.cos(a*math.pi/8),2), round(-9.5+4.9*math.sin(a*math.pi/8),2)] for a in range(16)]
world={"houses":houses,"tower":[-47,0],"trees":[[-42,-11],[42,-11],[-40,11],[40,11]],
       "lines":[{"id":"street","points":[[-70,0],[70,0]],"color":"#2f8cff","width":0.6},
                {"id":"ring","points":circle,"closed":True,"color":"#2f8cff","width":0.6,"hidden":True}]}
S=[]
def shot(at, **k): k["at"]=at; S.append(k)
L_PULSE={"street":"pulse"}
# 0 In this world, a glowing blue line runs right down the middle of town.
shot(0, time="day", lines=L_PULSE, crowd={"n":12,"center":[4,0],"spread":[14,4.2],"faces":["happy","neutral"],"anims":["idle","lookAround","wave"],"seed":4,"look":[4,0]},
     cam={"pos":[-34,11,0.5],"to":[-22,7,0.5],"look":[0,0,0],"lookTo":[10,0.5,0],"fov":50})
# 14 Nobody ever crosses it.
shot(14, time="day", crowd={"n":14,"center":[2,-1.7],"spread":[7,0.35],"faces":["neutral","worried"],"anims":["idle","cross","hips"],"seed":7,"look":[2,3]},
     actors=[{"id":"neighbor","pos":[0.5,1.6],"faceTo":[0.5,-3],"face":"neutral","anim":"cross"},{"id":"kidB","pos":[-1.5,1.5],"faceTo":[-1.5,-3],"face":"neutral"}],
     cam={"pos":[-9,1.0,0],"to":[-8,1.2,0],"look":[3,1.2,0],"fov":48})
# 18 Not once. Not ever.
shot(18, time="day", actors=[{"id":"kidA","pos":[0,-0.9],"rot":0,"face":"worried","anim":"nervous"}], lines=L_PULSE,
     cam={"pos":[2.6,1.4,3.0],"to":[2.3,1.4,2.7],"look":[0,1.1,-0.8],"fov":48})
# 22 Mr. Okafor the mailman
shot(22, time="day", actors=[{"id":"okafor","pos":[-2,-2],"rot":15,"face":"grin","anim":"wave","hold":"note"}], cam={"on":"okafor","shot":"medium","angle":15,"push":1})
# 26 throws letters over it like paper airplanes.
shot(26, time="day", actors=[{"id":"okafor","pos":[0,-1.3],"rot":0,"face":"happy","anim":"pointUp"},{"id":"neighbor","pos":[0,1.3],"rot":180,"face":"grin","anim":"armsUp"}],
     props=[{"type":"note","pos":[0.1,2.8,-1.0],"to":[0.2,2.9,1.1],"rot":40,"hop":0.8,"hops":1},{"type":"note","pos":[-0.1,2.6,-1.1],"to":[-0.3,3.4,0.2],"rot":-20},{"type":"note","pos":[0,2.7,-1.1],"to":[0.3,3.1,-0.4],"rot":80}],
     cam={"pos":[11,2.4,0.5],"to":[10.4,2.4,0.5],"look":[0,2.0,0],"fov":44})
# 33 Grandma Pearl lives on the north side.
shot(33, time="day", actors=[{"id":"pearl","pos":[-9,-4.6],"rot":0,"face":"happy","anim":"wave"}], cam={"on":"pearl","shot":"medium","angle":15,"push":1})
# 40 Her twin sister lives on the south side.
shot(40, time="day", actors=[{"id":"pearl2","pos":[-9,4.7],"rot":180,"face":"happy","anim":"wave"}], cam={"on":"pearl2","shot":"medium","angle":-15,"push":1})
# 48 They wave every morning,
shot(48, time="dawn", actors=[{"id":"pearl","pos":[-9,-1.1],"rot":0,"face":"happy","anim":"wave"},{"id":"pearl2","pos":[-9,1.1],"rot":180,"face":"happy","anim":"wave"}],
     cam={"pos":[1.2,2.0,0.4],"to":[0.6,2.0,0.4],"look":[-9,1.7,0],"fov":42})
# 52 but they've never hugged.
shot(52, time="dawn", actors=[{"id":"pearl","pos":[-9,-1.0],"rot":0,"face":"sad","anim":"holdBoth"},{"id":"pearl2","pos":[-9,1.1],"rot":180,"face":"sad"}],
     cam={"pos":[-6.0,2.2,2.3],"to":[-6.3,2.2,2.0],"look":[-9,1.9,-1.0],"fov":46})
# 56 Kids play catch across it,
shot(56, time="day", actors=[{"id":"kidA","pos":[3,-1.0],"rot":0,"face":"grin","anim":"armsUp"},{"id":"kidB","pos":[3,1.0],"rot":180,"face":"happy","anim":"point"}],
     props=[{"type":"ball","pos":[3,1.6,0.9],"to":[3,1.6,-0.9],"hop":1.4,"hops":1}],
     cam={"pos":[-4.5,1.7,0.1],"to":[-4.0,1.8,0.1],"look":[3,1.4,0],"fov":44})
# 61 and if the ball rolls over,
shot(61, time="day", lines=L_PULSE, actors=[{"id":"kidA","pos":[3,-1.6],"rot":0,"face":"worried","anim":"point"}],
     props=[{"type":"ball","pos":[3.4,0,-0.9],"to":[3.8,0,1.4],"spin":True}],
     cam={"pos":[4.6,0.7,3.4],"to":[4.6,0.8,3.2],"look":[3.4,0.6,-0.5],"fov":50})
# 67 it's gone for good.
shot(67, time="day", props=[{"type":"ball","pos":[8+0.5*(i%4),0,2.2+0.45*(i//4)],"color":c} for i,c in enumerate(["#e23b3b","#3b8be0","#f2c230","#46a35b","#e07a3b","#8e5bd0","#e23b3b","#f2c230","#3b8be0","#d05b9a","#46a35b","#e07a3b"])],
     actors=[{"id":"kidA","pos":[7.0,-1.3],"faceTo":[9,2.5],"face":"sad"}],
     cam={"pos":[9.4,1.6,-4.0],"to":[9.3,1.5,-3.6],"look":[9,0.7,1.5],"fov":50})
# 71 There's only one rule.
shot(71, time="dusk", lines={"street":"glow"}, cam={"pos":[-6,0.5,0],"to":[-4,0.45,0],"look":[10,0.1,0],"fov":46})
# 75 Never step over the line.
shot(75, time="dusk", crowd={"n":10,"center":[0,-1.6],"spread":[4.5,0.3],"faces":["suspicious","neutral"],"anims":["shake","cross","shake"],"seed":9,"look":"cam"}, lines=L_PULSE,
     cam={"pos":[0,1.6,4.6],"to":[0,1.5,4.0],"look":[0,1.4,-1.6],"fov":55})
# 80 Here's the weird part.
shot(80, time="night", lines={"street":"glow"}, cam={"pos":[3,5,4],"to":[1,4,3],"look":[-4,0,0],"lookTo":[-6,0,0],"fov":50})
# 84 Nobody remembers who painted it.
shot(84, time="day", crowd={"n":8,"center":[-3,-1.8],"spread":[3,0.3],"faces":["neutral","worried","suspicious"],"anims":["shrug","think","shrug"],"seed":12,"look":"cam"},
     cam={"pos":[-3,1.8,4.0],"to":[-3,1.7,3.6],"look":[-3,1.4,-1.8],"fov":52})
# 89 And every single morning, it looks freshly painted.
shot(89, time="dawn", lines={"street":"glow"}, cam={"pos":[-12,0.9,0.9],"to":[-4,0.6,0.6],"look":[0,0,0],"lookTo":[8,0,0],"fov":48})
# 97 Me?
shot(97, time="day", actors=[{"id":"me","pos":[-1.2,-5.2],"rot":0,"face":"happy","talk":True,"anim":"wave"}], cam={"on":"me","shot":"close","angle":10,"push":1})
# 98 I follow every rule.
shot(98, time="day", actors=[{"id":"me","pos":[2,-1.4],"rot":10,"face":"smug","anim":"nod"}], lines=L_PULSE, cam={"on":"me","shot":"full","angle":-20,"push":1})
# 102 My dog Pickles doesn't.
shot(102, time="day", actors=[{"id":"dog","pos":[2,-0.7],"rot":0,"anim":"wag"}], lines=L_PULSE, cam={"pos":[3.4,1.1,1.9],"to":[3.2,1.0,1.6],"look":[2,0.7,-0.4],"fov":48})
# 106 Last night, I threw his ball too hard.
shot(106, time="night", actors=[{"id":"me","pos":[0,-3.6],"rot":0,"face":"grin","anim":"pointUp"},{"id":"dog","pos":[1.3,-3.2],"rot":0,"anim":"wag"}],
     props=[{"type":"ball","pos":[0.2,2.8,-3.3],"to":[0.8,4.6,0.5],"ease":False}],
     cam={"pos":[-1.6,2.1,2.4],"to":[-1.4,2.2,2.0],"look":[0.2,2.0,-3.2],"fov":52})
# 114 It bounced once, twice,
shot(114, time="night", lines=L_PULSE, props=[{"type":"ball","pos":[0.8,0,-3.5],"to":[1.0,0,-0.6],"hop":1.2,"hops":2,"ease":False}],
     cam={"pos":[4.0,0.6,0.6],"to":[3.8,0.6,0.6],"look":[0.9,0.4,-1.8],"fov":50})
# 118 and rolled right over the line.
shot(118, time="night", lines={"street":"flash"}, props=[{"type":"ball","pos":[1.0,0,-0.9],"to":[1.2,0,1.6],"spin":True,"ease":False}],
     cam={"pos":[1.0,0.5,-2.6],"to":[1.0,0.5,-2.3],"look":[1.1,0.2,0.8],"fov":50})
# 124 And Pickles went after it.
shot(124, time="night", lines={"street":"pulse"}, actors=[{"id":"dog","pos":[1.2,-3.5],"walkTo":[1.4,3.0],"anim":"wag"}],
     cam={"pos":[-4.5,1.0,0.8],"to":[-4.2,1.0,0.8],"look":[1.2,0.6,0],"fov":50})
# 129 The whole street gasped.
shot(129, time="night", lines=L_PULSE, crowd={"n":12,"center":[0,-2.4],"spread":[4.5,0.9],"faces":["shocked","scared","surprised"],"anims":["scared","facepalm","scared"],"seed":14,"look":"cam"},
     cam={"pos":[0,1.8,4.4],"to":[0,1.7,3.8],"look":[0,1.5,-2.2],"fov":55,"shake":3})
# 133 The line started glowing brighter and brighter.
shot(133, time="night", lines={"street":"flash"}, cam={"pos":[-10,3,5],"to":[-6,9,4],"look":[0,0,0],"lookTo":[2,0,0],"fov":52,"shake":2})
# 140 Then Pickles trotted back with the ball in his mouth.
shot(140, time="night", lines={"street":"glow"}, actors=[{"id":"dog","pos":[1.2,3.0],"walkTo":[1.2,-1.8],"anim":"wag","hold":"ball"}],
     cam={"pos":[2.4,1.3,-4.6],"to":[2.0,1.1,-4.0],"look":[1.2,0.7,0.5],"fov":48})
# 150 And a note tied to his collar.
shot(150, time="night", lines={"street":"glow"}, actors=[{"id":"dog","pos":[1.2,-1.8],"rot":180,"anim":"tilt","holdL":"note","hold":"ball"}],
     cam={"pos":[2.2,1.5,-5.0],"to":[2.0,1.4,-4.6],"look":[1.2,0.8,-1.8],"fov":44})
# 157 It said, Finally.
shot(157, time="night", lines={"street":"glow"}, actors=[{"id":"me","pos":[1.0,-3.4],"rot":0,"faceAt":[[0,"surprised"],[0.5,"shocked"]],"anim":"hold","hold":"note"}],
     cam={"on":"me","shot":"close","angle":15,"push":1})
# 160 We've been waiting a hundred years
shot(160, time="night", lines={"street":"glow"}, crowd={"n":12,"center":[0,3.4],"spread":[5,1.6],"faces":["happy","grin","happy"],"anims":["wave","idle","wave"],"seed":18,"look":"cam"},
     cam={"pos":[0,1.4,-4.2],"to":[0,1.5,-3.4],"look":[0,1.6,3],"fov":55})
# 166 for someone brave enough.
shot(166, time="night", lines={"street":"glow"}, actors=[{"id":"me","pos":[1.0,-3.4],"rot":0,"face":"surprised","anim":"hold","hold":"note"}], cam={"on":"me","shot":"close","angle":-15,"push":1})
# 170 I didn't sleep all night.
shot(170, time="night", set="kitchen", actors=[{"id":"me","pos":[-0.9,1.6],"rot":30,"face":"worried","anim":"hold","hold":"note"},{"id":"dog","pos":[1.3,2.2],"rot":-30,"anim":"sit"}],
     cam={"pos":[0.6,2.1,7.2],"to":[0.5,2.0,6.6],"look":[0.2,1.1,1.8],"fov":50})
# 175 This morning, I opened our front door.
shot(175, time="dawn", actors=[{"id":"me","pos":[-1.2,-5.7],"rot":0,"face":"sleepy","anim":"idle"}], cam={"on":"me","shot":"medium","angle":10,"push":1})
# 182 The line wasn't in the street anymore.
shot(182, time="dawn", lines={"street":"off"}, crowd={"n":7,"center":[-4,-0.5],"spread":[8,3.2],"faces":["surprised","suspicious"],"anims":["lookAround","think","shrug"],"seed":24,"look":[-6,0]},
     cam={"pos":[-20,6,0.5],"to":[-17,5,0.5],"look":[-2,0,0],"fov":50})
# 189 It was painted in a circle
shot(189, time="dawn", lines={"street":"off","ring":"pulse"}, actors=[{"id":"me","pos":[-1.2,-5.7],"rot":0,"face":"shocked","anim":"scared"},{"id":"dog","pos":[0.4,-5.3],"rot":0,"anim":"tilt"}],
     cam={"pos":[0,9,5],"to":[0,15,6],"look":[0,0,-7.5],"lookTo":[0,0,-8.5],"fov":55})
# 195 around our house.
shot(195, time="dawn", lines={"street":"off","ring":"glow"}, actors=[{"id":"me","pos":[-1.2,-5.7],"rot":0,"face":"shocked","anim":"armsUp"}],
     cam={"pos":[-0.9,1.3,-1.8],"to":[-0.95,1.4,-2.3],"look":[-1.2,1.2,-5.7],"fov":52})
story={"title":"Don't Step Off The Path 🟦","time":"day","tail":1.6,"cast":cast,"world":world,"shots":S}
json.dump(story,open(sys.argv[1] if len(sys.argv)>1 else "story.json","w"),indent=1,ensure_ascii=False)
print(len(S),"shots")
