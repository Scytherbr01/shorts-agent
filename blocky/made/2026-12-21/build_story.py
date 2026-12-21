import json, sys
cast={
 "me":{"shirt":"#2fb0a8","pants":"#2b3a55","hair":"short","hairColor":"#6b3f1f","freckles":True,"scale":0.85},
 "pip":{"skin":"#f2c79b","shirt":"#f4efe6","pants":"#3a2e26","hair":"short","hairColor":"#d9b26a","hat":"baker","apron":True,"mustache":True,"scale":1.0},
 "dot":{"skin":"#8d5a3a","shirt":"#2b4a8a","pants":"#1d2a44","hair":"bun","hairColor":"#1d1a1a","hat":"cap","hatColor":"#1f3b6e","scale":1.0},
 "gus":{"skin":"#f6d5b5","shirt":"#8e5bd0","pants":"#444","hair":"short","hairColor":"#d6d6d6","glasses":True,"mustache":True,"vest":True,"scale":0.95},
 "nell":{"skin":"#c68a5c","shirt":"#e07a3b","pants":"#2b3a55","hair":"curly","hairColor":"#1d1a1a","scale":1.0},
 "rider":{"skin":"#e8b98f","shirt":"#d94a4a","pants":"#2b3a55","hair":"spiky","hairColor":"#d9b26a","hat":"cap","hatColor":"#3b8be0","scale":0.85},
 "dog1":{"kind":"dog"},
 "dog2":{"kind":"dog","fur":"#f2f2f2","spot":"#333"},
}
H=[]
def h(id,x,side,color,**o): d={"id":id,"x":x,"side":side,"color":color}; d.update(o); H.append(d)
h("home",0,"n","#6fa8c8",doorColor="#c0392b",roof="#3d4a5a")
h("nellh",9,"n","#b9a47e"); h("n3",-9,"n","#c98b52"); h("n4",18,"n","#d6c3a0"); h("n5",-18,"n","#c46a4a")
h("bakery",-9,"s","#e8c9a0",sign="BAKERY",awning="#c0392b",counter=True)
h("s2",0,"s","#b35a3c"); h("s3",9,"s","#a6784c"); h("s4",18,"s","#9c6b4e"); h("s5",-18,"s","#8f8f99")
TX=-32
world={"houses":H,"tower":[TX,0,90],"trees":[[-27,-9],[-27,9],[26,-10],[26,10]]}
S=[]
def shot(at,**k): k["at"]=at; S.append(k)
def P(t,x,y,z,**o): d={"type":t,"pos":[x,y,z]}; d.update(o); return d
DANCE=["dance","twist","robot","flail","spin","dance","chicken","twist"]
HAPPY=["happy","grin","happy","grin","surprised"]
CLOCKCAM={"pos":[TX+9,11.5,0],"to":[TX+8,11.5,0],"look":[TX,11.5,0],"fov":40}
BELFRY=dict(set="bedroom",window="#8fd0ff")
BELL=lambda **o: P("bell",0,3.3,-2.4,interior=True,**o)

# 0 In this world,
shot(0,clock=12,crowd={"n":20,"center":[-4,0],"spread":[9,2.6],"faces":HAPPY,"anims":DANCE,"look":[-4,8]},
     cam={"pos":[6,16,14],"to":[4,15,13],"look":[-8,0,0],"fov":55})
# 3 everyone dances at noon.
shot(3,clock=12,crowd={"n":14,"center":[-21,0],"spread":[3,3],"faces":HAPPY,"anims":DANCE,"look":"cam"},
     cam={"pos":[-12,3,1],"to":[-13,4,0.5],"look":[-26,8,0],"fov":58})
# 7 When the big clock hits twelve,
shot(7,clock=11.93,clockTo=12,clockStart=0.4,clockDur=1.0,cam=CLOCKCAM)
# 13 the whole town stops and dances.
shot(13,crowd={"n":16,"center":[2,0],"spread":[4,2.4],"faces":HAPPY,"anims":DANCE,"look":"cam"},
     cam={"pos":[2,2.6,5.6],"to":[2,2.5,5.0],"look":[2,1.3,-1.5],"fov":60})
# 19 Baker Pip dances with flour all over his face.
shot(19,actors=[{"id":"pip","pos":[-9.6,4.6],"rot":180,"face":"grin","anim":"dance","steam":True}],cam={"on":"pip","shot":"medium","angle":0,"push":1})
# 28 Officer Dot stops the traffic and does the robot.
shot(28,props=[P("bike",3.6,0,-0.6,rot=90)],actors=[{"id":"dot","pos":[2.2,1.4],"rot":10,"face":"neutral","anim":"robot"},
     {"id":"rider","pos":[3.8,-0.6],"y":0.52,"rot":-90,"face":"surprised","anim":"sit"}],
     cam={"pos":[2.8,2.0,5.6],"to":[2.8,1.9,5.1],"look":[2.8,1.3,0.4],"fov":58})
# 37 Grandpa Gus spins like a spinning top.
shot(37,actors=[{"id":"gus","pos":[9,-4.4],"rot":0,"face":"grin","anim":"spin","spinRate":9}],cam={"on":"gus","shot":"full","angle":0,"push":1})
# 44 Even the dogs wiggle.
shot(44,actors=[{"id":"dog1","pos":[-0.55,1],"rot":20,"anim":"wiggle"},{"id":"dog2","pos":[0.6,1.3],"rot":-20,"anim":"wiggle"}],
     cam={"pos":[0,1.3,5.4],"to":[0,1.2,4.9],"look":[0,0.5,1],"fov":55})
# 48 There's only one rule.
shot(48,actors=[{"id":"me","pos":[-1.2,-4.6],"rot":0,"face":"neutral","anim":"pointUp","talk":True}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 52 When the bell rings,
shot(52,**BELFRY,props=[BELL(swing=1)],cam={"pos":[0,1.4,2.2],"to":[0,1.3,1.8],"look":[0,2.6,-2.4],"fov":55,"shake":2})
# 56 you dance, no matter where you are.
shot(56,crowd={"n":12,"center":[4.5,-1.5],"spread":[3,2],"faces":HAPPY,"anims":["flail","robot","twist","dance","chicken","spin"],"look":"cam","seed":9},
     cam={"pos":[4.5,2.4,5.4],"to":[4.5,2.3,4.8],"look":[4.5,1.3,-1.5],"fov":60})
# 63 Halfway through a sandwich.
shot(63,set="kitchen",props=[P("bread",0.2,1.62,0.2,interior=True)],actors=[{"id":"nell","pos":[0,-1.4],"rot":0,"face":"surprised","anim":"twist","crumbs":True}],
     cam={"on":"nell","shot":"medium","angle":0,"push":1})
# 67 In the middle of a bike ride.
shot(67,props=[P("bike",0.4,0,0,rot=90,to=[6,0,0],ease=False)],actors=[{"id":"rider","pos":[-0.8,0.8],"rot":15,"face":"shocked","anim":"flail"}],
     cam={"pos":[-0.2,1.8,5.4],"to":[0.1,1.7,5.0],"look":[-0.1,1.0,0.3],"fov":58})
# 74 Here's the weird part.
shot(74,actors=[{"id":"me","pos":[-1.2,-4.6],"rot":0,"face":"smug","anim":"lean","talk":True}],cam={"on":"me","shot":"close","angle":20,"push":1})
# 78 Nobody knows who made the rule.
shot(78,crowd={"n":9,"center":[0,0],"spread":[2.6,1.4],"faces":["worried","neutral","suspicious"],"anims":["shrug","think","lookAround"],"look":"cam","seed":4},
     cam={"pos":[0,2.6,5.4],"to":[0,2.5,4.9],"look":[0,1.3,0],"fov":58})
# 84 And nobody has ever skipped it.
shot(84,clock=12,cam={"pos":[TX+11,1.2,3],"to":[TX+10,1.0,2.5],"look":[TX,11,0],"fov":60})
# 90 Me?
shot(90,actors=[{"id":"me","pos":[1.4,-4.6],"rot":0,"face":"happy","anim":"wave"}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 91 I'm the worst dancer in town.
shot(91,actors=[{"id":"me","pos":[1.4,-3.4],"rot":0,"face":"grin","anim":"flail"}],cam={"on":"me","shot":"full","angle":0,"push":1})
# 97 My arms flap like a chicken,
shot(97,actors=[{"id":"me","pos":[1.4,-3.4],"rot":0,"face":"happy","anim":"chicken"}],cam={"on":"me","shot":"medium","angle":-20,"push":1})
# 104 and my feet trip over each other.
shot(104,actors=[{"id":"me","pos":[1.4,-3.0],"rot":0,"face":"shocked","anim":"lie"}],cam={"pos":[1.4,3.4,-0.4],"to":[1.4,3.1,-0.6],"look":[1.4,0.3,-3.6],"fov":55})
# 110 Every day at noon, the whole street laughs at me.
shot(110,crowd={"n":12,"center":[0,-2.6],"spread":[3.4,1.3],"faces":["grin","happy","grin"],"anims":["point","cheer","point","idle"],"look":[0.5,2.5],"seed":5},
     actors=[{"id":"me","pos":[0.5,2.6],"rot":180,"face":"sad","anim":"idle"}],
     cam={"pos":[2.6,2.4,5.6],"to":[2.4,2.3,5.2],"look":[0,1.3,-1.6],"fov":58})
# 120 So yesterday, I made a plan.
shot(120,set="bedroom",props=[P("bed",2.4,0,-3.2,interior=True,color="#3b8be0")],actors=[{"id":"me","pos":[-0.4,-1.6],"rot":0,"face":"smug","anim":"think","talk":True}],
     cam={"on":"me","shot":"close","angle":0,"push":1})
# 126 At eleven fifty nine,
shot(126,clock=11.97,clockTo=11.983,clockDur=2,cam=CLOCKCAM)
# 130 I snuck up into the clock tower.
shot(130,clock=11.983,actors=[{"id":"me","pos":[-23,2.2],"walkTo":[-27.4,1.0],"face":"smug","anim":"idle","headTo":"cam"}],
     cam={"pos":[-29.4,1.8,4.4],"to":[-29.4,2.3,4.2],"look":[-25.6,1.2,1.4],"fov":58})
# 137 If I held the bell still,
shot(137,**BELFRY,props=[BELL()],actors=[{"id":"me","pos":[0,-1.1],"rot":0,"face":"worried","anim":"holdBoth"}],
     cam={"pos":[1.6,2.0,2.4],"to":[1.4,2.0,2.0],"look":[0,1.8,-1.6],"fov":55})
# 143 it couldn't ring.
shot(143,**BELFRY,props=[BELL()],actors=[{"id":"me","pos":[0,-1.1],"rot":0,"face":"grin","anim":"holdBoth"}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 146 No bell, no dancing.
shot(146,**BELFRY,props=[BELL()],actors=[{"id":"me","pos":[0,-1.1],"rot":0,"face":"smug","anim":"holdBoth","talk":True}],cam={"on":"me","shot":"close","angle":-25,"push":1})
# 150 The clock hit twelve.
shot(150,clock=11.983,clockTo=12,clockStart=0.3,clockDur=0.4,cam=dict(CLOCKCAM,shake=1.5))
# 154 The bell didn't ring.
shot(154,**BELFRY,props=[BELL()],actors=[{"id":"me","pos":[0,-1.1],"rot":0,"faceAt":[[0,"worried"],[0.9,"surprised"]],"anim":"holdBoth"}],
     cam={"pos":[-1.8,1.6,2.0],"to":[-1.6,1.6,1.6],"look":[0,1.8,-1.6],"fov":55})
# 158 I did it!
shot(158,**BELFRY,props=[BELL()],actors=[{"id":"me","pos":[0,-0.6],"rot":0,"face":"grin","anim":"cheer"}],cam={"on":"me","shot":"medium","angle":0,"push":1})
# 161 But down in the square, nobody cheered.
shot(161,clock=12,crowd={"n":16,"center":[-18,0],"spread":[4,3],"faces":["neutral"],"anims":["idle"],"look":[-10,0],"seed":11},
     cam={"pos":[TX+3,11,1],"to":[TX+3,10.6,0.6],"look":[-18,0,0],"fov":55})
# 168 Nobody moved at all.
shot(168,crowd={"n":10,"center":[-18,0],"spread":[3,2.4],"faces":["neutral"],"anims":["idle"],"look":[-10,0],"seed":11},
     cam={"pos":[-11,1.9,2.6],"to":[-11.3,1.9,2.4],"look":[-18,1.2,0],"fov":55})
# 172 The whole town turned, very slowly, and looked up at the tower.
shot(172,sky="gray",crowd={"n":16,"center":[-19,0],"spread":[4,3],"faces":["neutral","suspicious"],"anims":["idle"],"look":"cam","seed":11},
     cam={"pos":[TX+4,9,0],"to":[TX+3.5,9.5,0],"look":[-19,0.5,0],"fov":55})
# 184 Then the clock hands started spinning backwards.
shot(184,sky="gray",clock=12,clockSpin=-1.6,clockStart=0.3,cam=dict(CLOCKCAM,shake=2))
# 191 And from inside the walls, music started to play.
shot(191,**BELFRY,props=[BELL(swing=0.5)],actors=[{"id":"me","pos":[0.6,-0.4],"rot":-15,"face":"scared","anim":"scared"}],
     cam={"pos":[1.2,1.8,3.4],"to":[1.0,1.8,3.0],"look":[0.2,1.8,-1.6],"fov":55})
# 200 Just for me.
shot(200,**BELFRY,props=[BELL(swing=0.5)],actors=[{"id":"me","pos":[0.6,-0.4],"rot":0,"face":"scared","anim":"dance"}],cam={"on":"me","shot":"medium","angle":0,"push":1})
story={"title":"Everyone Dances at Noon 💃","time":"day","tail":1.6,"cast":cast,"world":world,"shots":S}
json.dump(story,open(sys.argv[1] if len(sys.argv)>1 else "story.json","w"),indent=1,ensure_ascii=False)
print(len(S),"shots")
