import json, sys
cast={
 "me":{"shirt":"#2fb0a8","pants":"#2b3a55","hair":"short","hairColor":"#6b3f1f","freckles":True,"scale":0.85},
 "finn":{"skin":"#f2c79b","shirt":"#6b7a8f","pants":"#3a2e26","hair":"short","hairColor":"#d6d6d6","mustache":True,"glasses":True,"vest":"#8a5a2b"},
 "rosa":{"skin":"#c68a5c","shirt":"#f2f2f2","pants":"#2b3a55","hair":"bun","hairColor":"#2a1d14","hat":"baker","apron":True,"blush":True},
 "tommy":{"skin":"#e0ac7e","shirt":"#e0a63b","pants":"#2b3a55","hair":"short","hairColor":"#3b2a1a","hat":"cap","hatColor":"#3b8be0","scale":0.72},
 "twinA":{"skin":"#f6d5b5","shirt":"#d94a4a","pants":"#2b3a55","hair":"curly","hairColor":"#c0642a","stripes":"#ffffff","scale":0.8},
 "twinB":{"skin":"#f6d5b5","shirt":"#3b8be0","pants":"#2b3a55","hair":"curly","hairColor":"#c0642a","stripes":"#ffffff","scale":0.8},
 "lucas":{"skin":"#8d5a3a","shirt":"#46a35b","pants":"#3a2e26","hair":"short","hairColor":"#1d1a1a"},
 "dog":{"kind":"dog"},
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
def P(t,x,y,z,**o): d={"type":t,"pos":[x,y,z],"interior":True}; d.update(o); return d
BR=dict(set="bedroom")
BED=[0.6,0,-2.6]
def bed(x=0.6,z=-2.6,color="#4a7fd0"): return P("bed",x,0,z,color=color)
# me lying in bed: feet toward +z
def lying(id,x,z,face="sleepy",**o): d={"id":id,"pos":[x,z],"y":0.62,"rot":0,"anim":"lie","face":face}; d.update(o); return d

# 0 In this world,
shot(0, time="dawn", cam={"pos":[-16,7,8],"to":[-10,6,7],"look":[0,2,-2],"lookTo":[4,2,-3],"fov":50})
# 3 whoever wakes up first each morning
shot(3, **BR, time="dawn", props=[bed(), P("clock",-0.9,0,-3.8,ring=True)],
     actors=[lying("lucas",0.6,-0.9,faceAt=[[0,"sleepy"],[0.6,"surprised"]])],
     cam={"pos":[0.6,4.6,-0.6],"to":[0.6,4.2,-1.0],"look":[0.6,0.8,-3.0],"fov":50})
# 9 gets to pick the weather.
shot(9, time="day", actors=[{"id":"lucas","pos":[0,-4.6],"rot":0,"face":"grin","anim":"pointUp","talk":False}],
     cam={"on":"lucas","shot":"medium","angle":15,"push":1})
# 14 Old Mr. Finn
shot(14, time="day", actors=[{"id":"finn","pos":[9,-4.8],"rot":0,"face":"smug","anim":"hips"}], cam={"on":"finn","shot":"close","angle":-10,"push":1})
# 16 once woke up at four in the morning
shot(16, **BR, time="night", props=[bed(color="#8a5a8a"), P("clock",-0.9,0,-3.8,ring=True)],
     actors=[lying("finn",0.6,-0.9,faceAt=[[0,"sleepy"],[0.7,"surprised"]])],
     cam={"pos":[0.6,4.6,-0.6],"to":[0.6,4.2,-1.0],"look":[0.6,0.8,-3.0],"fov":50})
# 25 and made it snow in July.
shot(25, time="day", weather="snow", snowCover=True,
     actors=[{"id":"finn","pos":[0,-1.5],"rot":180,"face":"grin","anim":"cheer"}],
     crowd={"n":6,"center":[0,1.0],"spread":[3.5,0.6],"faces":["shocked","surprised"],"anims":["scared","nervous"],"seed":5,"look":[0,-1.5]},
     cam={"pos":[0.8,2.2,-6.2],"to":[0.6,2.1,-5.6],"look":[0,1.8,0.2],"fov":55})
# 31 Rosa the baker is always up before sunrise,
shot(31, time="dawn", lanterns={"*":"on"}, actors=[{"id":"rosa","pos":[-9.2,5.0],"rot":180,"face":"happy","anim":"hold","hold":{"type":"bread","n":2}}],
     cam={"on":"rosa","shot":"medium","angle":-15,"push":1})
# 39 so most days are warm and sunny.
shot(39, time="day", crowd={"n":12,"center":[-2,0],"spread":[7,2.2],"faces":["happy","grin"],"anims":["wave","idle","cheer","nod"],"seed":8,"look":"cam"},
     cam={"pos":[-1,3.6,6.2],"to":[-1,3.2,5.4],"look":[-1,1.4,-1],"fov":55})
# 46 Little Tommy picked a rainbow
shot(46, time="day", props=[{"type":"cake","pos":[-0.9,0,-3.4]}],
     actors=[{"id":"tommy","pos":[0,-3.6],"rot":0,"face":"grin","anim":"cheer"}],
     cam={"on":"tommy","shot":"medium","angle":-10,"push":1})
# 50 rainbow ... for his birthday
shot(50, time="day", props=[{"type":"rainbow","pos":[0,0,-14],"r":11}],
     actors=[{"id":"tommy","pos":[0,-1],"rot":180,"face":"grin","anim":"cheer"}],
     crowd={"n":6,"center":[0,0.5],"spread":[4,1],"faces":["happy","surprised"],"anims":["cheer","pointUp"],"seed":3,"look":[0,-10]},
     cam={"pos":[0,1.4,5.2],"to":[0,1.6,4.6],"look":[0,4,-6],"fov":58})
# 54 And when the twins woke up at the exact same second,
shot(54, **BR, time="dawn", props=[bed(-1.3,-2.6,"#d94a4a"), bed(1.7,-2.6,"#3b8be0"), P("clock",0.2,0,-3.9,ring=True)],
     actors=[{"id":"twinA","pos":[-0.9,0.4],"rot":10,"faceAt":[[0,"sleepy"],[0.8,"shocked"]],"anim":"scared"},{"id":"twinB","pos":[1.3,0.4],"rot":-10,"faceAt":[[0,"sleepy"],[0.8,"shocked"]],"anim":"scared"}],
     cam={"pos":[0.2,2.4,6.0],"to":[0.2,2.3,5.2],"look":[0.2,1.4,-0.5],"fov":52})
# 65 it rained on one side of the street
shot(65, time="day", sky="gray", weather=[{"type":"rain","center":[0,-6],"spread":[16,3.5]},{"type":"snow","center":[0,6],"spread":[16,3.5]}],
     cam={"pos":[-16,3.2,0.5],"to":[-13,3.0,0.5],"look":[0,1.6,0],"fov":55})
# 73 and snowed on the other.
shot(73, time="day", sky="gray", weather=[{"type":"rain","center":[0,-2.2],"spread":[4,1.6],"n":500},{"type":"snow","center":[0,2.2],"spread":[4,1.6],"n":400}],
     actors=[{"id":"twinA","pos":[0,-1.6],"rot":90,"face":"sad","anim":"cross"},{"id":"twinB","pos":[0,1.6],"rot":90,"face":"grin","anim":"cheer"}],
     cam={"pos":[7.4,2.0,0],"to":[6.8,2.0,0],"look":[0,1.4,0],"fov":58})
# 78 There's only one rule.
shot(78, time="dawn", cam={"pos":[3,10,8],"to":[0,9,6],"look":[0,0,-2],"lookTo":[-3,0,-2],"fov":50})
# 82 Once you pick, you can't go back to sleep.
shot(82, **BR, time="day", props=[bed(color="#8a5a8a")],
     actors=[{"id":"finn","pos":[-1.6,-0.4],"rot":20,"face":"sleepy","anim":"shake"}],
     cam={"on":"finn","shot":"medium","angle":0,"push":1})
# 91 Here's the weird part.
shot(91, time="dawn", lanterns={"*":"on"}, cam={"pos":[-6,2.4,3],"to":[6,2.4,3],"look":[-6,2.6,-7],"lookTo":[6,2.6,-7],"fov":50})
# 95 Nobody knows who won until they look out the window.
shot(95, time="day", sky="gray", weather="rain",
     actors=[{"id":"rosa","pos":[-1.2,-4.6],"rot":0,"face":"surprised","headUp":25},{"id":"finn","pos":[1.2,-4.6],"rot":0,"face":"shocked","headUp":25}],
     cam={"pos":[0,2.0,1.8],"to":[0,2.0,1.2],"look":[0,2.3,-4.8],"fov":52})
# 105 Me?
shot(105, time="day", actors=[{"id":"me","pos":[-1.2,-5.0],"rot":0,"face":"happy","anim":"wave","talk":True}], cam={"on":"me","shot":"close","angle":10,"push":1})
# 106 I have never, ever woken up first.
shot(106, **BR, time="day", props=[bed()], actors=[lying("me",0.6,-0.9,face="sleepy")],
     cam={"pos":[0.6,4.6,-0.6],"to":[0.6,4.2,-1.0],"look":[0.6,0.8,-3.0],"fov":50})
# 113 So last night, I set forty alarms.
CLK=[P("clock",x,0,z,color=c,rot=r) for x,z,c,r in [(-2.6,-0.5,"#e23b3b",20),(-2.0,0.3,"#3b8be0",-10),(-3.0,0.9,"#46a35b",5),(2.4,0.4,"#e0a63b",-25),(2.9,-0.6,"#8e5bd0",15),(1.9,1.2,"#e23b3b",0)]]
shot(113, **BR, time="night", props=[bed()]+CLK,
     actors=[{"id":"me","pos":[-0.4,0.6],"rot":0,"face":"smug","anim":"hold","hold":{"type":"clock","color":"#e23b3b"}}],
     cam={"pos":[-0.2,2.6,5.6],"to":[-0.2,2.4,4.8],"look":[0,1.4,0],"fov":50})
# 120 Under my bed, in my shoes,
shot(120, **BR, time="night", props=[bed(), P("clock",0.3,0,-1.2,color="#3b8be0"), P("clock",1.0,0,-0.8,color="#e0a63b")],
     actors=[{"id":"me","pos":[-1.4,0.6],"rot":30,"face":"grin","anim":"offer","hold":{"type":"clock","color":"#46a35b"}}],
     cam={"pos":[0.2,0.9,3.6],"to":[0.4,0.8,3.0],"look":[0.2,0.6,-1],"fov":52})
# 126 even inside the fridge.
shot(126, set="kitchen", time="night", props=[P("fridge",-4.4,0,-3.6), P("clock",-4.4,1.0,-3.4,color="#e23b3b"), P("clock",0.2,1.6,0.2,color="#8e5bd0")],
     actors=[{"id":"me","pos":[-2.6,-1.6],"rot":10,"face":"smug","anim":"offer","hold":{"type":"clock","color":"#46a35b"}}],
     cam={"pos":[-1.0,2.4,3.4],"to":[-1.2,2.3,2.8],"look":[-3.4,1.6,-2.4],"fov":52})
# 130 At three in the morning,
shot(130, **BR, time="night", props=[bed(), P("clock",-0.9,0,-3.8,ring=True)]+[dict(c,ring=True) for c in CLK],
     actors=[lying("me",0.6,-0.9,face="sleepy")], cam={"pos":[-0.4,1.4,1.8],"to":[-0.3,1.4,1.4],"look":[-1.0,0.4,-3.6],"fov":50})
# 135 the whole house started ringing.
shot(135, time="night", lanterns={"*":"on"}, cam={"on":"house:home","shot":"wide","angle":10,"push":1,"shake":5})
# 140 I jumped out of bed and yelled,
shot(140, **BR, time="night", props=[bed()]+[dict(c,ring=True) for c in CLK],
     actors=[{"id":"me","pos":[-0.3,0.8],"rot":0,"face":"grin","anim":"jump"}], cam={"pos":[-0.2,2.6,5.6],"to":[-0.2,2.4,4.8],"look":[0,1.4,0],"fov":50})
# 147 "Snow day!"
shot(147, **BR, time="night", actors=[{"id":"me","pos":[-0.3,0.8],"rot":0,"face":"grin","anim":"cheer","talk":True}], cam={"on":"me","shot":"close","angle":0,"push":1})
# 149 Then I ran outside.
shot(149, time="night", lanterns={"*":"on"}, actors=[{"id":"me","pos":[-1.2,-5.4],"walkTo":[1.5,0.5],"anim":"run","face":"grin","walkEase":False,"walkDur":1.4,"endRot":0}],
     cam={"pos":[4,2.4,5],"to":[3.6,2.4,4.4],"look":[-0.5,1.4,-3],"lookTo":[1,1.4,0],"fov":52})
# 153 But there was no snow.
shot(153, time="night", lanterns={"*":"on"}, actors=[{"id":"me","pos":[1.5,0.5],"rot":0,"faceAt":[[0,"grin"],[0.5,"surprised"]],"anim":"lookAround"}], cam={"on":"me","shot":"close","angle":15,"push":1})
# 158 There was no sun.
shot(158, time="night", lanterns={"*":"on"}, cam={"pos":[0,1.2,6],"to":[0,1.0,6],"look":[0,9,-12],"lookTo":[0,11,-12],"fov":55})
# 162 The whole town was standing in the street,
shot(162, time="night", lanterns={"*":"on"}, crowd={"n":18,"center":[0,-1.5],"spread":[8,2.4],"faces":["worried","scared","surprised"],"anims":["idle","nervous","lookAround"],"seed":12,"look":[0,8]},
     cam={"pos":[0,6.0,5.8],"to":[0,5.4,5.2],"look":[0,1.0,-2],"fov":58})
# 170 staring up at a black sky.
shot(170, time="night", lanterns={"*":"on"}, actors=[{"id":"rosa","pos":[-1.1,0],"rot":0,"face":"worried","headUp":30},{"id":"finn","pos":[0.3,0.2],"rot":0,"face":"scared","headUp":30},{"id":"tommy","pos":[1.5,0.4],"rot":0,"face":"surprised","headUp":30}],
     cam={"pos":[0.2,1.4,4.8],"to":[0.2,1.4,4.2],"look":[0.2,2.3,0],"fov":58})
# 176 Someone had woken up before me.
shot(176, time="night", lanterns={"*":"flicker"}, actors=[{"id":"me","pos":[1.5,0.5],"rot":0,"face":"scared","anim":"nervous"}], cam={"on":"me","shot":"close","angle":-15,"push":1})
# 182 And they picked night.
shot(182, time="night", lanterns={"*":{"mode":"goOff","at":0.2,"stagger":0.1}}, cam={"pos":[-30,4,4],"to":[-33,6,3],"look":[-47,9,0],"lookTo":[-47,11,0],"fov":50})
# 186 That was three days ago.
shot(186, time="night", lanterns={"*":"on"}, props=[{"type":"bench","pos":[1.5,0,-4.2]}],
     actors=[{"id":"me","pos":[1.5,-4.2],"y":0.1,"rot":0,"face":"sad","anim":"sit"},{"id":"dog","pos":[3.0,-3.6],"rot":-30,"anim":"sit"}],
     cam={"pos":[2,2.0,0.5],"to":[2,1.9,-0.2],"look":[2,1.2,-4.2],"fov":52})
# 191 The sun still hasn't come up.
shot(191, time="night", lanterns={"*":"on"}, cam={"pos":[-8,1.6,3],"to":[-8,2.2,3],"look":[20,3,-1],"fov":52})
# 197 And this morning, I found a note on my window.
shot(197, **BR, time="night", props=[bed()], actors=[{"id":"me","pos":[-2.5,-3.2],"rot":0,"faceAt":[[0,"worried"],[0.6,"surprised"]],"anim":"hold","hold":"note"}],
     cam={"pos":[-1.6,2.5,0.6],"to":[-1.8,2.4,0.0],"look":[-2.5,2.4,-4.2],"fov":52})
# 207 It said, "Better luck tomorrow."
shot(207, **BR, time="night", actors=[{"id":"me","pos":[-2.5,-3.2],"rot":0,"faceAt":[[0,"surprised"],[0.9,"shocked"]],"anim":"hold","hold":"note"}], cam={"on":"me","shot":"extreme","angle":0,"push":1,"shake":2})
story={"title":"First Awake Picks the Weather ☀️","time":"day","tail":1.6,"cast":cast,"world":world,"shots":S}
json.dump(story,open(sys.argv[1] if len(sys.argv)>1 else "story.json","w"),indent=1,ensure_ascii=False)
print(len(S),"shots")
