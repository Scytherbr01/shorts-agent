import json, sys
cast={
 "me":{"shirt":"#2fb0a8","pants":"#2b3a55","hair":"short","hairColor":"#6b3f1f","freckles":True,"scale":0.85},
 "mom":{"skin":"#f2c79b","shirt":"#d05b9a","pants":"#3a2e26","hair":"long","hairColor":"#6b3f1f","scale":1.0},
 "pickett":{"skin":"#e0ac7e","shirt":"#6b7a8f","pants":"#3a2e26","hair":"short","hairColor":"#9a9a9a","mustache":True,"hat":"cap","hatColor":"#3b8be0","scale":1.0},
 "rosa":{"skin":"#f6d5b5","shirt":"#8e5bd0","pants":"#3a2e26","hair":"bun","hairColor":"#d6d6d6","glasses":True,"apron":True,"scale":0.92},
 "drum1":{"skin":"#8d5a3a","shirt":"#d94a4a","pants":"#222","hair":"spiky","hairColor":"#1d1a1a","scale":0.95},
 "drum2":{"skin":"#f2c79b","shirt":"#46a35b","pants":"#222","hair":"spiky","hairColor":"#d9b26a","scale":0.95},
 "grouch":{"skin":"#e8b98f","shirt":"#555b66","pants":"#2a2a2a","hair":"none","mustache":True,"hat":"top","scale":1.0},
 "nell":{"skin":"#c68a5c","shirt":"#e07a3b","pants":"#2b3a55","hair":"curly","hairColor":"#1d1a1a","scale":1.0},
 "otto":{"skin":"#f6d5b5","shirt":"#3b8be0","pants":"#444","hair":"short","hairColor":"#d9b26a","glasses":True,"scale":1.0},
 "pig1":{"kind":"dog","fur":"#f4a6b8","spot":"#e98aa0"},
 "pig2":{"kind":"dog","fur":"#f7b8c6","spot":"#f4a6b8"},
 "eyes":{"shadow":True,"opacity":0.55,"eyeColor":"#ffe14a","scale":0.9},
}
H=[]
def h(id,x,side,color,**o): d={"id":id,"x":x,"side":side,"color":color}; d.update(o); H.append(d)
h("home",0,"n","#6fa8c8",doorColor="#c0392b",roof="#3d4a5a")
h("pick",-9,"n","#c98b52"); h("nell",9,"n","#b9a47e"); h("n4",-18,"n","#9c6b4e"); h("n5",18,"n","#d6c3a0"); h("n6",27,"n","#c46a4a")
h("bakery",-9,"s","#e8c9a0",sign="BAKERY",awning="#c0392b",counter=True)
h("s2",0,"s","#b35a3c"); h("s3",9,"s","#a6784c"); h("s4",-18,"s","#c98b52"); h("s5",18,"s","#8f8f99")
h("l1",-36,"n","#f2a7c3",w=6,h=4); h("l2",-27,"n","#bfe3f0",w=6,h=4)
h("grump",40,"s","#5a5a62",roof="#2a2a2a",doorColor="#2a2a2a")
h("farm",70,"s","#d9b26a",sign="PIG FARM",roof="#7a3a2a")
h("rosa",-60,"n","#f4c2cf",roof="#8e5bd0"); h("dr1",-69,"n","#d94a4a",roof="#222"); h("dr2",-51,"n","#46a35b",roof="#222")
world={"houses":H,"tower":[60,0],"trees":[[44,12],[36,12],[48,4],[-42,-11],[-44,11]]}
BASE={x["id"]:(x["x"],-7 if x["side"]=="n" else 7,0 if x["side"]=="n" else 180) for x in H}
STREET=["pick","nell","n4","n5","n6","bakery","s2","s3","s4","s5"]
def slide(ids,dx,legs=False,dur=None,start=0,z=None):
    m={}
    for i in ids:
        x,zz,r=BASE[i]; sgn=1 if zz<0 else -1
        d={"pos":[x,zz],"to":[x+dx*sgn,zz if z is None else z],"legs":legs,"moveStart":start}
        if dur: d["moveDur"]=dur
        m[i]=d
    return m
S=[]
def shot(at,**k): k["at"]=at; S.append(k)
def P(t,x,y,z,**o): d={"type":t,"pos":[x,y,z]}; d.update(o); return d
NL={"*":"on"}

# 0 In this world,
shot(0,time="night",lanterns=NL,houseMoves=slide(STREET,7,dur=3.2),cam={"pos":[-2,30,4],"to":[0,29,3],"look":[0,0,-6],"fov":55})
# 3 the houses move at night.
shot(3,time="night",lanterns=NL,houseMoves=slide(["s3","s2","s5"],-9,dur=2.4),cam={"pos":[3,1.9,-3.2],"to":[3.5,1.9,-3.2],"look":[5,2.6,7],"fov":55,"shake":1.5})
# 8 Every morning, you wake up on a different street,
shot(8,time="dawn",actors=[{"id":"nell","pos":[7.8,-4.6],"rot":0,"face":"surprised","anim":"lookAround"}],cam={"on":"nell","shot":"medium","angle":15,"push":1})
# 17 next to brand new neighbours.
shot(17,time="dawn",actors=[{"id":"nell","pos":[7.6,-4.6],"rot":-35,"face":"worried","anim":"wave"},{"id":"otto","pos":[10.2,-4.6],"rot":35,"face":"surprised","anim":"wave"}],
     cam={"pos":[8.9,2.0,3.0],"to":[8.9,1.9,2.4],"look":[8.9,1.5,-4.6],"fov":58})
# 22 Mr Pickett went to bed next to the bakery.
shot(22,time="dusk",lanterns=NL,houseMoves={"bakery":{"pos":[0,-7],"rot":0}},actors=[{"id":"pickett","pos":[-5.2,-4.2],"rot":-15,"face":"sleepy","anim":"wave"}],
     cam={"pos":[-3.4,2.4,4.6],"to":[-3.4,2.3,4.0],"look":[-3.4,2.4,-6],"fov":55})
# 31 He woke up next to a pig farm.
shot(31,time="dawn",houseMoves={"farm":{"pos":[0,-7],"rot":0}},actors=[{"id":"pickett","pos":[-5.8,-4.2],"rot":30,"face":"shocked","anim":"scared"},
     {"id":"pig1","pos":[-2.8,-3.6],"rot":-120,"anim":"sniff"},{"id":"pig2","pos":[-1.6,-2.4],"rot":-60,"anim":"wag"}],
     cam={"pos":[-3.6,2.2,4.6],"to":[-3.6,2.1,4.0],"look":[-3.6,1.8,-5],"fov":55})
# 39 Granny Rosa fell asleep by the lake.
shot(39,time="dusk",lanterns=NL,props=[P("pond",-55.5,0,-2.0,r=3),P("bench",-60,0,-3.2)],actors=[{"id":"rosa","pos":[-60,-3.4],"y":0.42,"rot":0,"face":"sleepy","anim":"sit"}],
     cam={"pos":[-61.5,2.2,1.6],"to":[-61.3,2.1,1.1],"look":[-59,1.2,-3.6],"fov":55})
# 46 She woke up stuck between two drummers.
shot(46,time="day",houseMoves={"dr1":{"pos":[-67,-7]},"dr2":{"pos":[-53,-7]}},props=[P("drum",-62.2,0,-3.8),P("drum",-57.8,0,-3.8,color="#3b8be0")],
     actors=[{"id":"rosa","pos":[-60,-4.4],"rot":0,"face":"angry","anim":"facepalm","steam":True},{"id":"drum1","pos":[-62.2,-4.6],"rot":20,"face":"grin","anim":"nod"},{"id":"drum2","pos":[-57.8,-4.6],"rot":-20,"face":"grin","anim":"nod"}],
     cam={"pos":[-60,2.3,4.6],"to":[-60,2.2,3.8],"look":[-60,1.5,-4.4],"fov":55,"shake":1.6})
# 53 Nobody knows where their house will go.
shot(53,time="day",crowd={"n":10,"center":[0,-2],"spread":[3,1.6],"faces":["worried","surprised","neutral"],"anims":["shrug","lookAround","shrug","think"],"look":"cam"},
     cam={"pos":[0,2.8,4.8],"to":[0,2.7,4.4],"look":[0,1.3,-2],"fov":58})
# 60 There's only one rule.
shot(60,time="dusk",lanterns=NL,actors=[{"id":"me","pos":[-1.2,-4.6],"rot":0,"face":"neutral","anim":"pointUp","talk":True}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 64 When the ground starts to rumble,
shot(64,time="dusk",lanterns={"*":"flicker"},houseMoves={k:{"rumble":1.5} for k in ["home","pick","nell","s2","s3","bakery","n4","n5","s4","s5"]},
     cam={"pos":[3,1.0,3],"to":[2.6,1.0,2.4],"look":[-3,2.6,-6],"fov":55,"shake":4})
# 70 you stay inside and you hold on tight.
shot(70,set="bedroom",time="night",props=[P("bed",0.6,0,-3.2,interior=True,color="#3b8be0"),P("clock",2.3,1.0,-4.2,interior=True,ring=True)],
     actors=[{"id":"me","pos":[-0.6,-1.8],"rot":10,"face":"scared","anim":"holdBoth"}],cam={"on":"me","shot":"medium","angle":0,"push":1,"shake":4})
# 78 Here's the weird part.
shot(78,time="dusk",lanterns=NL,actors=[{"id":"me","pos":[-1.2,-4.6],"rot":0,"face":"smug","anim":"lean","talk":True}],cam={"on":"me","shot":"close","angle":20,"push":1})
# 82 The houses don't move at random.
shot(82,time="day",cam={"pos":[-4,30,4],"to":[0,30,4],"look":[0,0,-6],"fov":55})
# 88 They go where they want to be.
shot(88,time="day",houseMoves={"s3":{"pos":[14,7],"to":[9,7],"rot":180}},cam={"pos":[6.5,2.2,-1.5],"to":[7.0,2.2,-1.6],"look":[10,2.6,7],"fov":55})
# 95 Lonely houses drift together.
shot(95,time="dusk",lanterns=NL,houseMoves={"l1":{"pos":[-37,-7],"to":[-31.05,-7],"moveDur":2.0},"l2":{"pos":[-19,-7],"to":[-24.95,-7],"moveDur":2.0}},
     cam={"pos":[-28,4.2,10.5],"to":[-28,3.8,9.0],"look":[-28,2.6,-8],"fov":55})
# 99 Grumpy houses end up at the very edge of town.
shot(99,time="dusk",lanterns={"grump":"flicker","*":"on"},actors=[{"id":"grouch","pos":[41.2,4.8],"rot":180,"face":"angry","anim":"cross"}],
     cam={"pos":[40.4,2.2,0.2],"to":[40.4,2.1,0.8],"look":[41,1.9,5.6],"fov":55})
# 109 Me?
shot(109,time="day",actors=[{"id":"me","pos":[1.4,-4.6],"rot":0,"face":"happy","anim":"wave"}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 110 My house has never moved.
shot(110,time="day",actors=[{"id":"me","pos":[1.6,-4.2],"rot":40,"face":"happy","anim":"point","headTo":"cam"}],cam={"pos":[2.2,2.2,3.6],"to":[1.9,2.2,3.0],"look":[0.2,2.6,-6],"fov":55})
# 115 Not once, in my whole life.
shot(115,time="day",actors=[{"id":"me","pos":[1.2,-4.4],"rot":0,"face":"neutral","anim":"shake","talk":True}],cam={"on":"me","shot":"close","angle":-15,"push":1})
# 121 Every night, the whole town slides past my window,
shot(121,time="night",lanterns=NL,houseMoves=slide(["s2","s3","s4","s5","bakery"],-12,dur=4.5),
     cam={"pos":[1,1.8,-4.4],"to":[1,1.8,-4.0],"look":[0,2.2,7],"fov":55})
# 130 and we just sit there.
shot(130,set="kitchen",time="night",actors=[{"id":"me","pos":[-0.8,-1.3],"rot":0,"face":"sleepy","anim":"lean"},{"id":"mom","pos":[0.9,-1.4],"rot":-10,"face":"neutral","anim":"hips"}],
     cam={"pos":[0,2.1,3.4],"to":[0,2.0,3.0],"look":[0,1.5,-1.3],"fov":55})
# 135 Mom says it's because our house is happy right where it is.
shot(135,set="kitchen",time="night",actors=[{"id":"mom","pos":[0.6,-1.4],"rot":-10,"face":"happy","anim":"shrug","talk":True}],cam={"on":"mom","shot":"close","angle":0,"push":1})
# 147 But last night, I couldn't sleep.
shot(147,set="bedroom",time="night",props=[P("bed",0,0,-3.2,interior=True,color="#3b8be0"),P("clock",1.7,1.0,-4.2,interior=True)],
     actors=[{"id":"me","pos":[0,-1.5],"y":0.62,"rot":0,"face":"worried","anim":"lie"}],cam={"pos":[0,4.6,-1.2],"to":[0,4.3,-1.4],"look":[0,0.8,-3.6],"fov":55})
# 153 So I broke the rule, and I peeked outside.
shot(153,time="night",lanterns=NL,houseMoves={"home":{"door":"opening","doorDur":1.2}},actors=[{"id":"me","pos":[-1.2,-6.5],"rot":20,"face":"worried","anim":"lookAround"}],
     cam={"pos":[0.4,1.9,-2.2],"to":[0.3,1.9,-2.6],"look":[-1.2,1.4,-6.6],"fov":55})
# 162 The houses weren't sliding.
shot(162,time="night",lanterns=NL,houseMoves=slide(["s3","s5"],-7,legs=True,dur=3),cam={"pos":[6,0.5,1.2],"to":[6.5,0.5,1.0],"look":[10,1.6,7],"fov":58})
# 166 They were walking, on big blocky legs.
shot(166,time="night",lanterns=NL,houseMoves={"s3":{"pos":[14,7],"to":[6,7],"rot":180,"legs":True}},cam={"pos":[8,0.9,2.6],"to":[8.3,0.8,2.6],"look":[9,1.4,7],"fov":58})
# 173 And every single one of them was walking the long way around our house.
W={}
for i,hid in enumerate(["pick","nell","n4","s2","s3"]):
    W[hid]={"pos":[20+i*10,5],"to":[-14+i*10,5],"rot":-90,"legs":True}
shot(173,time="night",lanterns=NL,houseMoves=W,actors=[{"id":"me","pos":[-1.2,-5.4],"rot":0,"face":"shocked","anim":"idle"}],
     cam={"pos":[-8,20,14],"to":[-6,19,13],"look":[2,0,-1],"fov":55})
# 187 Like they were scared of it.
shot(187,time="night",lanterns=NL,houseMoves={"nell":{"pos":[2,10],"to":[12,11],"rot":90,"rotTo":110,"legs":True,"rumble":1.2}},
     cam={"pos":[-7,1.8,-1],"to":[-6,1.8,-0.8],"look":[6,2.8,10],"fov":55})
# 193 Then our front door creaked open.
shot(193,time="night",lanterns={"home":"flicker","*":"on"},houseMoves={"home":{"door":"opening","doorStart":0.3,"doorDur":1.5}},
     actors=[{"id":"me","pos":[1.8,-4.2],"rot":-150,"face":"scared","anim":"scared","headTo":[-1.2,-7]}],
     cam={"pos":[1.6,1.7,-0.6],"to":[1.4,1.7,-1.0],"look":[-0.6,1.4,-6.8],"fov":55})
# 199 All by itself.
shot(199,time="night",lanterns={"home":{"mode":"goOff","at":0.8},"*":"on"},houseMoves={"home":{"door":"opening","doorStart":0,"doorDur":2.5}},
     actors=[{"id":"eyes","pos":[-1.0,-6.75],"rot":0,"face":"neutral","fadeTo":0.85,"fadeStart":0.6,"fadeDur":1.2,"opacity":0.2}],
     cam={"pos":[0.8,1.6,-3.4],"to":[0.5,1.6,-4.2],"look":[-1.1,1.5,-7],"fov":55,"shake":2})
story={"title":"The Houses Move at Night 🏘️","time":"day","tail":1.6,"cast":cast,"world":world,"shots":S}
json.dump(story,open(sys.argv[1] if len(sys.argv)>1 else "story.json","w"),indent=1,ensure_ascii=False)
print(len(S),"shots")
