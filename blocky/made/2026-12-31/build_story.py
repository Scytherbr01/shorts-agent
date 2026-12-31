import json, sys, math, random
# Your Steps Glow: everywhere you walk leaves a glowing line in your own color for one day.
# New renderer feature: line modes {"mode":"draw","from":0,"to":1,"start":s,"dur":s} (line grows along its points) and {"fade":{"start","dur"}}.
cast={
 "me":{"shirt":"#2f6fe0","pants":"#2b3a55","hair":"short","hairColor":"#6b3f1f","freckles":True,"scale":0.85},
 "dog":{"kind":"dog"},
 "mom":{"skin":"#f2c79b","shirt":"#c0397a","pants":"#3a2e46","hair":"long","hairColor":"#6b3f1f"},
 "pike":{"skin":"#e8b98f","shirt":"#ff8a2a","pants":"#444","hair":"short","hairColor":"#8a8a8a","mustache":True,"glasses":True},
 "nell":{"skin":"#f6d5b5","shirt":"#f4efe6","pants":"#3a2e26","hair":"bun","hairColor":"#c0703a","hat":"baker","apron":True},
 "tia":{"skin":"#a8693f","shirt":"#ff6fc8","pants":"#7a4a8a","hair":"pigtails","hairColor":"#1d1a1a","scale":0.72},
 "k1":{"skin":"#f6d5b5","shirt":"#3fcf5a","hair":"curly","hairColor":"#c0703a","scale":0.85},
 "k2":{"skin":"#a8693f","shirt":"#a35bd6","hair":"short","hairColor":"#1d1a1a","scale":0.85},
}
H=[]
def h(id,x,side,color,**o): d={"id":id,"x":x,"side":side,"color":color}; d.update(o); H.append(d)
h("home",0,"n","#6fa8c8",doorColor="#c0392b",roof="#3d4a5a")
h("n2",-9,"n","#c98b52",doorColor="#6b3f8a"); h("pike",9,"n","#b9a47e",doorColor="#2f5d8a",roof="#6d2f22"); h("tia",18,"n","#d9c27a",doorColor="#c0397a"); h("n5",-18,"n","#c46a4a",roof="#4a3b33")
h("bakery",-9,"s","#e8c9a0",sign="BAKERY",awning="#c0392b",counter=True)
h("s2",0,"s","#b35a3c",roof="#5b3a28"); h("s3",9,"s","#a6784c"); h("s4",18,"s","#9c6b4e"); h("s5",-18,"s","#8f8f99")
BLUE="#2f8cff"
rnd=random.Random(7); sp=[[18,-2.4]]
for i in range(34):
    x,z=sp[-1]; a=rnd.uniform(0,6.283); x=min(21,max(15,x+math.cos(a)*1.4)); z=min(-0.4,max(-4.4,z+math.sin(a)*1.4)); sp.append([round(x,2),round(z,2)])
circ=[[round(-9+0.85*math.cos(i*0.628),2),round(4.9+0.6*math.sin(i*0.628),2)] for i in range(10)]
LINES=[
 {"id":"pike","points":[[7.8,-5.9],[7.8,-1.6],[-8.4,-1.6],[-8.4,4.0],[-9.4,4.0],[-9.4,-0.9],[8.6,-0.9],[8.6,-5.9]],"color":"#ff8a2a","width":0.35,"hidden":True},
 {"id":"nell","points":circ,"closed":True,"color":"#ffe14a","width":0.28,"hidden":True},
 {"id":"tia","points":sp,"color":"#ff6fc8","width":0.28,"hidden":True},
 {"id":"k1","points":[[-5,-2.3],[5,-2.3]],"color":"#3fcf5a","width":0.35,"hidden":True},
 {"id":"g1","points":[[-16,-5.4],[-16,-0.2],[3.6,-0.2],[3.6,5.4]],"color":"#3fcf5a","width":0.35,"hidden":True},
 {"id":"g2","points":[[16.8,5.4],[16.8,0.6],[-6,0.6],[-6,-5.2]],"color":"#a35bd6","width":0.35,"hidden":True},
 {"id":"g3","points":[[-20,2.2],[12,2.2],[12,-5.4]],"color":"#ff4a4a","width":0.35,"hidden":True},
 {"id":"me","points":[[-1.2,-5.9],[-1.2,-3.0],[24,-3.0]],"color":BLUE,"width":0.35,"hidden":True},
 {"id":"myst","points":[[-1.2,-5.9],[-1.2,-0.4],[-34,-0.4],[-35.5,-3.6],[-49,-3.6]],"color":BLUE,"width":0.35,"hidden":True},
 {"id":"ahead","points":[[-49,-3.6],[-56,-3.6],[-58,-1.2],[-66,-1.2]],"color":BLUE,"width":0.35,"hidden":True},
]
world={"houses":H,"tower":[-40,0,90],"lines":LINES,
 "trees":[[-27,-9],[-27,9],[26,-10],[26,10],[-50,-8],[-53,1.5],[-58,-7.5],[-62,3],[-64,-5],[-60,-11],[-68,0.5]]}
S=[]
def P(t,x,y,z,**o): d={"type":t,"pos":[x,y,z]}; d.update(o); return d
ALL={k:"on" for k in ["pike","nell","tia","g1","g2","g3","me"]}
def shot(at,**k):
    k["at"]=at; k.setdefault("time","dusk"); S.append(k)

# 0 In this world,
shot(0,lines=ALL,cam={"pos":[-10,7,5.5],"to":[-5,6.5,5.5],"look":[2,0,-1.5],"fov":60})
# 3 everywhere you walk leaves a glowing line on the ground.
shot(3,lines={"k1":{"mode":"draw","start":0,"dur":3.4,"ease":False}},actors=[{"id":"k1","pos":[-5,-2.3],"walkTo":[5,-2.3],"walkDur":3.4,"face":"happy"}],
     cam={"pos":[-3,1.9,2.6],"to":[3,1.9,2.6],"look":[-2.4,0.8,-2.3],"lookTo":[3.6,0.8,-2.3],"fov":58})
# 13 Everybody's line is a different color,
shot(13,lines=ALL,crowd={"n":6,"center":[2,0],"spread":[8,2],"faces":["happy","neutral"],"anims":["idle","wave"],"seed":3,"look":"cam"},
     cam={"pos":[4,8,5.5],"to":[2,7,5.0],"look":[1,0,-1],"fov":58})
# 19 and it lasts for one day.
shot(19,clock=8,clockSpin=3,cam={"pos":[-31,11.5,0],"to":[-32,11.5,0],"look":[-40,11.5,0],"fov":40})
# 25 Mister Pike's orange line goes from his door
shot(25,lines={"pike":"on"},actors=[{"id":"pike","pos":[7.8,-4.9],"rot":10,"face":"happy","anim":"point"}],cam={"on":"pike","shot":"medium","angle":15,"push":1})
# 34 to the bakery and back,
shot(34,lines={"pike":{"mode":"draw","from":0.12,"to":0.3,"start":0,"dur":1.5,"ease":False}},actors=[{"id":"pike","pos":[4.0,-1.6],"walkTo":[0.6,-1.6],"walkDur":1.5,"face":"happy","anim":"hold","hold":"bread"}],
     cam={"pos":[2.6,2.6,3.2],"to":[-0.6,2.6,3.2],"look":[3.6,0.8,-1.6],"lookTo":[0.2,0.8,-1.6],"fov":60})
# 38 every single morning.
shot(38,time="dawn",lines={"pike":"glow"},actors=[{"id":"pike","pos":[-8.4,-1.6],"rot":0,"face":"grin","anim":"hold","hold":"bread"}],cam={"on":"pike","shot":"medium","angle":-10,"push":1})
# 41 Baker Nell's line
shot(41,lines={"nell":"on"},actors=[{"id":"nell","pos":[-9,4.9],"rot":180,"face":"happy","anim":"wave"}],cam={"on":"nell","shot":"medium","angle":10,"push":1})
# 45 is one tiny circle behind her counter.
shot(45,lines={"nell":"glow"},actors=[{"id":"nell","pos":[-9,4.9],"rot":180,"face":"smug","anim":"hips"}],cam={"pos":[-9,5.2,1.0],"to":[-9,4.6,1.6],"look":[-9,0.4,4.9],"fov":55})
# 51 Little Tia's line
shot(51,lines={"tia":"on"},actors=[{"id":"tia","pos":[18,-2.4],"rot":0,"face":"grin","anim":"cheer"}],cam={"on":"tia","shot":"close","angle":-10,"push":1})
# 54 looks like a plate of spaghetti.
shot(54,lines={"tia":"glow"},actors=[{"id":"tia","pos":[19,-1.8],"rot":30,"face":"grin","anim":"spin"}],cam={"pos":[18,9.5,3.4],"to":[18,8.5,2.8],"look":[18,0,-2.4],"fov":58})
# 60 So everybody always knows where everybody has been.
shot(60,time="night",lines=ALL|{"pike":"on","nell":"on"},crowd={"n":10,"center":[0,0.5],"spread":[7,2.5],"faces":["happy","neutral","smug"],"anims":["idle","lookAround","nod"],"seed":8,"look":"cam"},
     cam={"pos":[0,4.5,6.0],"to":[0,3.8,5.2],"look":[0,0.6,-0.8],"fov":60})
# 68 There's only one rule.
shot(68,lines={"me":"on"},actors=[{"id":"me","pos":[0.6,-4.0],"rot":0,"face":"neutral","anim":"pointUp"}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 72 Never step on somebody else's line.
shot(72,lines={"pike":"glow"},actors=[{"id":"k2","pos":[0.4,-3.4],"walkTo":[0.4,0.6],"walkDur":2.2,"rot":0,"face":"scared","anim":"jump"}],
     cam={"pos":[5.4,1.6,1.4],"to":[5.0,1.6,1.2],"look":[0.4,0.9,-1.4],"fov":60})
# 78 Here's the weird part.
shot(78,actors=[{"id":"me","pos":[0.6,-4.0],"rot":0,"face":"suspicious","anim":"lean"}],cam={"on":"me","shot":"close","angle":20,"push":1})
# 82 At sunrise, every line fades away,
F={k:{"mode":"on","fade":{"start":0.4,"dur":3.4}} for k in ["pike","tia","g1","g2","g3","me"]}
shot(82,time="dawn",lines=F,cam={"pos":[-4,7,5.5],"to":[-2,6.6,5.2],"look":[3,0,-1.2],"fov":60})
# 88 and the whole street starts clean.
shot(88,time="day",cam={"pos":[-14,2.6,2.5],"to":[-6,2.6,2.5],"look":[6,1.2,-1],"fov":58})
# 94 Me?
shot(94,time="day",actors=[{"id":"me","pos":[0.6,-4.0],"rot":0,"face":"happy","anim":"wave"}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 95 My line is blue.
shot(95,lines={"me":"glow"},actors=[{"id":"me","pos":[-1.2,-3.6],"rot":10,"face":"grin","anim":"point"}],cam={"pos":[0.6,2.4,0.4],"to":[0.4,2.2,0],"look":[-1.2,0.6,-3.8],"fov":58})
# 99 Nobody else in town is blue.
shot(99,time="night",lines=ALL,crowd={"n":8,"center":[3,0.4],"spread":[6,2],"faces":["neutral","suspicious"],"anims":["shrug","cross","idle"],"seed":11,"look":"cam"},
     actors=[{"id":"me","pos":[-1.2,-3.0],"rot":20,"face":"smug","anim":"hips"}],cam={"pos":[1,6.5,6.2],"to":[0,6,5.6],"look":[0,0,-1.6],"fov":60})
# 105 I walk to school, I walk home,
shot(105,lines={"me":{"mode":"draw","from":0.2,"to":0.35,"dur":1.9,"ease":False}},actors=[{"id":"me","pos":[3,-3.0],"walkTo":[6.5,-3.0],"walkDur":1.9,"face":"neutral","anim":"hold","hold":"book"}],
     cam={"pos":[3.2,1.7,1.4],"to":[6.7,1.7,1.4],"look":[3.2,0.9,-3],"lookTo":[6.7,0.9,-3],"fov":56})
# 112 I walk my dog.
shot(112,lines={"me":"on"},actors=[{"id":"me","pos":[8,-3.0],"walkTo":[6,-3.0],"walkDur":1.4,"face":"sleepy"},{"id":"dog","pos":[7,-2.3],"walkTo":[5,-2.3],"walkDur":1.4,"anim":"wag"}],
     cam={"pos":[7.2,1.6,1.8],"to":[5.8,1.6,1.8],"look":[7.2,0.8,-2.6],"lookTo":[5.8,0.8,-2.6],"fov":58})
# 116 Boring.
shot(116,actors=[{"id":"me","pos":[0.6,-4.0],"rot":0,"face":"sleepy","anim":"shrug"}],cam={"on":"me","shot":"close","angle":-10,"push":1})
# 117 But this morning, the street wasn't clean.
shot(117,time="dawn",lines={"myst":"glow"},cam={"pos":[3,4.5,4.5],"to":[2,4,4.0],"look":[-8,0,-1.5],"fov":58})
# 124 There was a fresh blue line I never walked.
shot(124,time="dawn",lines={"myst":"glow"},actors=[{"id":"me","pos":[-1.2,-4.9],"rot":0,"faceAt":[[0,"surprised"],[0.6,"shocked"]],"anim":"scared","headUp":20}],cam={"on":"me","shot":"close","angle":15,"push":1})
# 133 It started at my front door.
shot(133,time="dawn",lines={"myst":"glow"},cam={"pos":[-1.2,0.9,0.6],"to":[-1.2,1.3,-0.4],"look":[-1.2,0.6,-6.4],"fov":56})
# 139 It went past the bakery,
shot(139,time="dawn",lines={"myst":"glow"},cam={"pos":[-3,1.8,2.6],"to":[-8,1.8,2.6],"look":[-12,0.6,-0.4],"lookTo":[-16,0.6,-0.4],"fov":60})
# 144 past the clock tower,
shot(144,time="dawn",lines={"myst":"glow"},cam={"pos":[-30,3.5,-7],"to":[-31,3.8,-6.6],"look":[-41,1.6,-1.2],"fov":62})
# 148 all the way to the edge of town.
shot(148,time="dawn",lines={"myst":"glow"},cam={"pos":[-38,3.2,2],"to":[-41,2.8,1.4],"look":[-50,0.4,-3.6],"fov":58})
# 156 Mom said I must have been sleepwalking.
shot(156,time="dawn",set="kitchen",actors=[{"id":"mom","pos":[0.9,2.2],"rot":-40,"face":"happy","anim":"shrug","talk":True},{"id":"me","pos":[-0.9,2.2],"rot":40,"face":"worried","anim":"idle"}],
     cam={"pos":[0,2.0,7.0],"to":[0,1.9,6.4],"look":[0,1.3,2.0],"fov":58})
# 163 But my shoes were dry,
shot(163,time="dawn",set="kitchen",actors=[{"id":"me","pos":[-1.2,1.6],"rot":20,"face":"suspicious","anim":"think","headUp":25}],cam={"on":"me","shot":"medium","angle":10,"push":1})
# 168 and our door was still locked from the inside.
shot(168,time="dawn",set="kitchen",props=[P("door",-5.8,0,-0.5,rot=90,interior=True,closed=True,color="#c0392b")],
     actors=[{"id":"me","pos":[-1.6,2.2],"rot":-20,"face":"worried","anim":"point"}],cam={"pos":[-0.4,2.0,6.4],"to":[-0.6,2.0,6.0],"look":[-3.3,1.3,0.5],"fov":60})
# 177 Then my dog sniffed the line,
shot(177,time="dawn",lines={"myst":"glow"},actors=[{"id":"dog","pos":[-6,-0.9],"walkTo":[-4,-0.5],"walkDur":2,"anim":"sniff"}],cam={"pos":[-2.2,0.8,1.4],"to":[-2.4,0.8,1.2],"look":[-4.6,0.3,-0.5],"fov":54})
# 183 and wagged.
shot(183,time="dawn",lines={"myst":"glow"},actors=[{"id":"dog","pos":[-4,-0.4],"rot":20,"anim":"wag","headUp":10}],cam={"pos":[-3.0,1.3,2.8],"to":[-3.1,1.25,2.5],"look":[-4,0.5,-0.4],"fov":55})
# 185 Like he knew who made it.
shot(185,time="dawn",lines={"myst":"glow"},actors=[{"id":"me","pos":[-3,0.4],"rot":-30,"face":"suspicious","anim":"think"},{"id":"dog","pos":[-4,-0.4],"rot":20,"anim":"tilt"}],
     cam={"pos":[-2.0,1.7,4.6],"to":[-2.2,1.7,4.2],"look":[-3.4,0.8,0],"fov":58})
# 191 So I put my foot on the end of the line.
shot(191,time="dawn",lines={"myst":"glow"},actors=[{"id":"me","pos":[-47.4,-1.6],"walkTo":[-48.8,-3.4],"walkDur":2,"face":"worried"},{"id":"dog","pos":[-46.4,-1.4],"rot":-60,"anim":"wag"}],
     cam={"pos":[-52.5,1.4,-0.6],"to":[-52.3,1.3,-0.8],"look":[-48.4,0.6,-2.8],"fov":58})
# 202 And it started to grow.
shot(202,time="dawn",lines={"myst":"glow","ahead":{"mode":"glow","draw":{"from":0,"to":0.2,"start":0.4,"dur":2.4}}},
     actors=[{"id":"me","pos":[-48.8,-3.4],"rot":-90,"faceAt":[[0,"worried"],[0.9,"shocked"]],"anim":"idle"}],
     cam={"pos":[-50.5,1.8,4.2],"to":[-50.5,1.7,3.8],"look":[-50.5,0.6,-3.4],"fov":60})
# 207 Step by step, away from me.
shot(207,time="dawn",lines={"myst":"glow","ahead":{"mode":"glow","draw":{"from":0.2,"to":0.5,"start":0,"ease":False}}},
     cam={"pos":[-50,0.7,-2.4],"to":[-51,0.7,-2.4],"look":[-56,0.2,-3.4],"lookTo":[-58,0.2,-2.8],"fov":56})
# 213 Like something invisible was walking,
shot(213,time="dawn",lines={"myst":"glow","ahead":{"mode":"glow","draw":{"from":0.5,"to":0.85,"start":0,"ease":False}}},
     actors=[{"id":"me","pos":[-48.8,-3.4],"rot":-90,"face":"scared","anim":"scared"},{"id":"dog","pos":[-48.4,-2.2],"rot":-90,"anim":"wag"}],
     cam={"pos":[-44,3,0],"to":[-44.6,3.3,-0.2],"look":[-51.5,0.5,-3.4],"fov":62})
# 218 and it wanted me to follow.
shot(218,time="dawn",lines={"myst":"glow","ahead":{"mode":"pulse","draw":{"from":0.85,"to":1,"start":0}}},
     actors=[{"id":"me","pos":[-48.8,-3.4],"rot":-60,"face":"shocked","anim":"idle","headTo":[-60,-1.2]}],cam={"on":"me","shot":"close","angle":-20,"push":1})
story={"title":"Your Steps Glow 👣","time":"dusk","tail":1.8,"cast":cast,"world":world,"shots":S}
json.dump(story,open(sys.argv[1] if len(sys.argv)>1 else "story.json","w"),indent=1,ensure_ascii=False)
print(len(S),"shots")
