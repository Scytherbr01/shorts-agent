import json, sys
# Laughing Grows Flowers: every time you laugh, a flower pops out of the ground where you stand, and it turns to face whoever grew it.
# New renderer features: props "flower"/"flowers" (patch: w d n seed colors h size; face:[x,z], turnTo+turnStart/turnDur, growAt / growStart+growDur),
# prop "patch" (flat dirt ground), human anim "laugh", dog anim "chase" (spins after its tail).
cast={
 "me":{"shirt":"#3fa9f5","pants":"#2b3a55","hair":"curly","hairColor":"#5a3a22","freckles":True,"scale":0.85},
 "dog":{"kind":"dog"},
 "mom":{"skin":"#f2c79b","shirt":"#d4587a","pants":"#3a2e46","hair":"long","hairColor":"#5a3a22"},
 "dad":{"skin":"#f2c79b","shirt":"#4a8f6a","pants":"#3b3b3b","hair":"short","hairColor":"#5a3a22","glasses":True},
 "pell":{"skin":"#f2d2b6","shirt":"#c86bd6","pants":"#5a4a6a","hair":"curly","hairColor":"#e0e0e0","blush":True,"glasses":True},
 "tom":{"skin":"#e8b98f","shirt":"#f4efe6","pants":"#3a2e26","hair":"short","hairColor":"#2a1f1a","hat":"baker","apron":True,"mustache":True},
 "stone":{"skin":"#e6b48c","shirt":"#6b5a4a","pants":"#3a3430","hair":"short","hairColor":"#9a9a9a","mustache":True,"vest":True},
 "kid":{"skin":"#a8693f","shirt":"#ff8a2a","pants":"#4a4a7a","hair":"pigtails","hairColor":"#1d1a1a","scale":0.8},
 "kid2":{"skin":"#f6d5b5","shirt":"#3fcf5a","pants":"#2b3a55","hair":"spiky","hairColor":"#e0c050","scale":0.78},
}
H=[]
def h(id,x,side,color,**o): d={"id":id,"x":x,"side":side,"color":color}; d.update(o); H.append(d)
h("home",0,"n","#6fa8c8",doorColor="#c0392b",roof="#3d4a5a")
h("pell",9,"n","#e0a0b0",doorColor="#8a3a6a",roof="#6d2f42"); h("n3",-9,"n","#c98b52",doorColor="#2f5d8a"); h("n4",18,"n","#b9a47e"); h("n5",-18,"n","#c46a4a",roof="#4a3b33")
h("stone",0,"s","#8f8a84",doorColor="#3a3430",roof="#2a2626")
h("bakery",-9,"s","#e8c9a0",sign="BAKERY",awning="#c0392b",counter=True)
h("s3",9,"s","#a6784c"); h("s4",18,"s","#9c6b4e"); h("s5",-18,"s","#8f8f99")
world={"houses":H,"tower":[-30,0,90],"trees":[[-27,-9],[-27,9],[26,-10],[26,10],[27.5,-8.5]]}
def P(t,x,y,z,**o): d={"type":t,"pos":[x,y,z]}; d.update(o); return d
WIN=[1.6,-7.0]          # my bedroom window (home, north side)
PELL=[8.6,-4.4]
def pell_yard(**o):
    d=dict(w=6.4,d=3.4,n=130,h=1.0,seed=21,face=PELL); d.update(o); return P("flowers",9,0,-4.0,**d)
def daisies(**o): return P("flowers",-9,0,4.2,w=6,d=2.6,n=70,h=0.7,seed=5,colors=["#ffffff","#fbf6e6"],center="#f2b51c",face=[-9.6,5.2],**o)
def dirt(): return P("patch",0,0,4.4,w=6.6,d=3.2)
def stone_yard(**o):
    d=dict(w=6.6,d=3.2,n=170,h=0.8,seed=33,face=WIN); d.update(o); return P("flowers",0,0,4.4,**d)
def stone_more(): return [P("flowers",-4.5,0,4.2,w=2.2,d=3,n=40,h=0.8,seed=41,face=WIN),P("flowers",4.5,0,4.2,w=2.2,d=3,n=40,h=0.8,seed=42,face=WIN)]
HELD={"type":"flower","h":0.45,"size":0.8,"color":"#ffd23a","center":"#c98a1a"}
S=[]
def shot(at,**k):
    k["at"]=at; k.setdefault("time","day"); k.setdefault("props",[]); k.setdefault("lanterns",{"*":"off"}); S.append(k)

# 0 In this world,
shot(0,props=[pell_yard(),daisies()],cam={"pos":[-12,9,6],"to":[-6,8,5.5],"look":[3,1,-2],"fov":60})
# 3 every time you laugh,
shot(3,actors=[{"id":"kid","pos":[-3,0.5],"rot":0,"face":"happy","anim":"laugh","talk":True}],cam={"on":"kid","shot":"close","angle":10,"push":1})
# 7 a flower pops out of the ground right where you're standing.
shot(7,actors=[{"id":"kid","pos":[-3,0.5],"rot":0,"faceAt":[[0,"happy"],[0.9,"surprised"],[1.8,"grin"]],"anim":"laugh","talk":True}],
     props=[P("flower",-2.6,0,1.05,growAt=0.7,h=0.8,size=1.2,color="#ff5a8a",face=[-3,0.5]),P("flower",-3.35,0,0.95,growAt=1.5,h=0.7,size=1.1,color="#ffd23a",face=[-3,0.5])],
     cam={"pos":[-3,1.3,5.2],"to":[-3,1.3,4.7],"look":[-3,1.1,0.6],"fov":54})
# 18 Missus Pell laughs at everything,
shot(18,actors=[{"id":"pell","pos":PELL,"rot":0,"face":"happy","anim":"laugh","talk":True}],
     props=[pell_yard(n=60),P("flower",8.1,0,-3.6,growAt=0.5,face=PELL,size=1.2),P("flower",9.2,0,-3.5,growAt=1.1,face=PELL,size=1.2,color="#b06bff")],
     cam={"on":"pell","shot":"medium","angle":-15,"push":1})
# 23 so her yard is a jungle.
shot(23,actors=[{"id":"pell","pos":PELL,"rot":0,"face":"grin","anim":"wave"}],props=[pell_yard(),P("flowers",9,0,-2.2,w=6.4,d=1,n=40,h=1.3,seed=9,face=PELL)],
     cam={"pos":[9,4.5,3.2],"to":[9,3.6,2.2],"look":[8.8,0.9,-3.8],"fov":56})
# 29 Baker Tom laughs at his own jokes,
shot(29,actors=[{"id":"tom","pos":[-9.6,5.2],"rot":180,"face":"happy","anim":"laugh","talk":True,"hold":"bread"}],props=[daisies()],
     cam={"on":"tom","shot":"medium","angle":15,"push":1})
# 36 so his bakery is full of daisies.
shot(36,actors=[{"id":"tom","pos":[-9.6,5.2],"rot":180,"face":"grin","anim":"hips"}],props=[daisies(),P("flowers",-7.4,0,6.1,w=3,d=0.6,n=20,h=1.25,seed=6,colors=["#ffffff"],face=[-9.6,5.2])],
     cam={"pos":[-9,3.6,-1.8],"to":[-9,3.2,-1.0],"look":[-9,1.2,4.6],"fov":58})
# 43 Grumpy Mister Stone hasn't laughed in thirty years.
shot(43,actors=[{"id":"stone","pos":[0.4,4.6],"rot":180,"face":"angry","anim":"cross"}],props=[dirt()],cam={"on":"stone","shot":"close","angle":10,"push":1})
# 51 His yard is just dirt.
shot(51,actors=[{"id":"stone","pos":[0.4,5.6],"rot":180,"face":"angry","anim":"cross"}],props=[dirt()],
     cam={"pos":[0,3.8,-2.2],"to":[0,3.2,-1.2],"look":[0,0.6,4.6],"fov":56})
# 56 There's only one rule.
shot(56,actors=[{"id":"me","pos":[-0.4,-4.4],"rot":0,"face":"neutral","anim":"pointUp"}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 60 Never, ever pick somebody else's flower.
shot(60,actors=[{"id":"kid2","pos":[10.4,-2.4],"rot":-150,"face":"smug","anim":"point"},{"id":"pell","pos":[8.0,-4.4],"rot":30,"face":"angry","anim":"hips","talk":False}],
     props=[pell_yard()],cam={"pos":[10.6,2.0,1.6],"to":[10.2,1.9,1.0],"look":[9.2,1.0,-3.6],"fov":56})
# 66 Here's the weird part.
shot(66,actors=[{"id":"me","pos":[-0.4,-4.4],"rot":0,"face":"suspicious","anim":"lean"}],cam={"on":"me","shot":"close","angle":20,"push":1})
# 70 Every flower turns its head
shot(70,actors=[{"id":"pell","pos":[10.6,-4.9],"rot":-30,"face":"happy","anim":"idle"}],props=[P("flowers",8.6,0,-3.2,w=3.2,d=1.6,n=40,h=0.9,seed=71,size=1.3,face=[6,1],turnTo=[10.6,-4.9],turnStart=0.5,turnDur=1.4)],
     cam={"pos":[7.8,1.1,-0.6],"to":[7.9,1.1,-0.9],"look":[9.4,0.9,-3.8],"fov":50})
# 76 to look at the person who grew it.
shot(76,actors=[{"id":"pell","pos":[9.8,-5.0],"rot":-10,"face":"happy","anim":"wave","walkTo":[7.6,-4.8],"walkDur":2.4}],
     props=[P("flowers",8.8,0,-3.2,w=4,d=1.6,n=45,h=0.9,seed=72,size=1.2,face=[9.8,-5.0],turnTo=[7.6,-4.8],turnStart=0.1,turnDur=2.3)],
     cam={"pos":[8.8,1.4,0.6],"to":[8.6,1.4,0.2],"look":[8.7,1.0,-4.0],"fov":54})
# 83 All day long.
shot(83,time="dusk",actors=[{"id":"pell","pos":[9.0,-5.0],"rot":0,"face":"sleepy","anim":"sit"}],props=[pell_yard(),P("bench",9.0,0,-5.3)],lanterns={"*":"on"},
     cam={"pos":[9,3.4,0.6],"to":[9,3.6,1.2],"look":[9,1.0,-5.0],"fov":54})
# 86 Me?
shot(86,actors=[{"id":"me","pos":[-0.4,-4.4],"rot":0,"face":"happy","anim":"wave"}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 87 I've never grown a single flower.
shot(87,actors=[{"id":"me","pos":[-0.4,-4.4],"rot":0,"face":"worried","anim":"shrug"}],cam={"on":"me","shot":"full","angle":-15,"push":1})
# 93 Not one.
shot(93,actors=[{"id":"me","pos":[-0.4,-4.4],"rot":0,"face":"worried","anim":"idle"}],cam={"pos":[2.6,1.0,-0.6],"to":[2.4,1.0,-0.9],"look":[-0.4,0.7,-4.4],"fov":50})
# 95 And I laugh all the time.
shot(95,actors=[{"id":"me","pos":[-0.4,-4.4],"rot":0,"face":"happy","anim":"laugh","talk":True}],cam={"on":"me","shot":"medium","angle":15,"push":1})
# 101 I laugh at cartoons.
shot(101,set="kitchen",actors=[{"id":"me","pos":[-1.4,2.4],"rot":20,"face":"happy","anim":"laugh","talk":True,"holdL":"remote"}],
     cam={"pos":[-0.8,2.0,6.2],"to":[-0.9,1.9,5.6],"look":[-1.3,1.6,2.4],"fov":52})
# 105 I laugh at my dog chasing his tail.
shot(105,actors=[{"id":"me","pos":[-1.4,-4.0],"rot":30,"face":"happy","anim":"laugh","talk":True},{"id":"dog","pos":[0.1,-3.0],"rot":0,"anim":"chase"}],
     cam={"pos":[-0.4,1.8,1.6],"to":[-0.4,1.7,1.0],"look":[-0.6,0.9,-3.4],"fov":56})
# 113 I laugh at Dad's terrible jokes.
shot(113,set="kitchen",actors=[{"id":"dad","pos":[1.0,2.2],"rot":-40,"face":"grin","anim":"shrug","talk":True},{"id":"me","pos":[-1.0,2.3],"rot":40,"face":"happy","anim":"laugh"}],
     cam={"pos":[0,2.0,7.0],"to":[0,1.9,6.4],"look":[0,1.4,2.0],"fov":58})
# 119 And every time,
shot(119,actors=[{"id":"me","pos":[-0.4,-4.4],"rot":0,"face":"happy","anim":"laugh","talk":True}],cam={"on":"me","shot":"full","angle":-10,"push":1})
# 122 the ground under my feet stays empty.
shot(122,actors=[{"id":"me","pos":[-0.4,-4.4],"rot":0,"faceAt":[[0,"happy"],[0.8,"worried"]],"anim":"idle"}],
     cam={"pos":[-3.4,1.0,-0.6],"to":[-3.2,1.0,-0.9],"look":[-0.4,0.7,-4.4],"fov":50})
# 129 Mom says some kids are just late bloomers.
shot(129,set="kitchen",actors=[{"id":"mom","pos":[0.9,2.2],"rot":-40,"face":"happy","anim":"offer","talk":True},{"id":"me","pos":[-0.9,2.2],"rot":40,"face":"worried","anim":"idle"}],
     cam={"pos":[0,2.0,7.0],"to":[0,1.9,6.4],"look":[0,1.3,2.0],"fov":58})
# 137 Then this morning, I looked out my window.
shot(137,time="dawn",set="bedroom",props=[P("bed",3.0,0,-2.4,interior=True,color="#3a6ad0")],
     actors=[{"id":"me","pos":[-2.5,-2.4],"rot":180,"faceAt":[[0,"sleepy"],[1.2,"neutral"]],"anim":"idle"}],
     cam={"pos":[-2.3,2.6,-4.3],"to":[-2.35,2.5,-4.4],"look":[-2.5,1.9,-2.2],"fov":56})
# 145 Mister Stone's yard was covered in flowers.
shot(145,time="dawn",props=[stone_yard()],lanterns={"*":"on"},cam={"pos":[1.6,2.7,-6.3],"to":[1.4,2.5,-5.6],"look":[0.2,0.6,4.2],"fov":54})
# 152 Thousands of them.
shot(152,time="dawn",props=[stone_yard()]+stone_more(),lanterns={"*":"on"},cam={"pos":[0,12,-3],"to":[0,10,-2.4],"look":[0,0,4.2],"fov":60})
# 155 Every color.
shot(155,time="dawn",props=[stone_yard()],lanterns={"*":"on"},cam={"pos":[-2.4,1.8,1.4],"to":[2.2,1.8,1.4],"look":[-0.6,0.5,4.2],"lookTo":[0.8,0.5,4.2],"fov":50})
# 157 And every single one was turned toward my window.
shot(157,time="dawn",props=[stone_yard()],lanterns={"*":"on"},windows={"home":"on"},cam={"pos":[0.2,1.3,6.2],"to":[0.4,1.9,5.8],"look":[1.2,1.6,-6.5],"fov":56})
# 166 Every laugh I ever laughed had been growing in his yard.
shot(166,time="dawn",actors=[{"id":"me","pos":[1.0,-3.6],"rot":0,"faceAt":[[0,"shocked"],[1.6,"happy"]],"anim":"idle"}],props=[stone_yard(face=[1.0,-3.6])]+stone_more(),lanterns={"*":"on"},
     cam={"pos":[0.6,2.3,6.2],"to":[0.7,2.1,5.6],"look":[1.0,1.0,-3.6],"fov":50})
# 177 Then somebody knocked on my door.
shot(177,time="dawn",set="kitchen",props=[P("door",-5.8,0,-0.5,rot=90,interior=True,closed=True,knock=2.6)],dings=None,
     actors=[{"id":"me","pos":[-3.4,0.6],"rot":-45,"face":"surprised","anim":"idle"}],
     cam={"pos":[-1.6,2.2,4.8],"to":[-1.8,2.1,4.4],"look":[-4.6,1.5,0.0],"fov":58})
# 183 It was Mister Stone,
shot(183,time="dawn",actors=[{"id":"stone","pos":[-1.2,-2.6],"rot":180,"face":"neutral","anim":"idle"}],props=[stone_yard()],lanterns={"*":"on"},
     cam={"pos":[-1.2,1.9,-5.6],"to":[-1.2,1.9,-5.1],"look":[-1.2,1.7,-2.6],"fov":56})
# 187 holding one tiny yellow flower.
shot(187,time="dawn",actors=[{"id":"stone","pos":[-1.2,-2.6],"rot":180,"face":"neutral","anim":"offer"}],props=[P("flower",-0.78,1.1,-3.45,h=0.45,size=1.0,color="#ffd23a",center="#c98a1a",face=[1.6,-5.4])],lanterns={"*":"on"},
     cam={"pos":[1.6,2.2,-5.4],"to":[1.3,2.1,-5.1],"look":[-1.2,1.5,-2.6],"fov":50})
# 192 He said, "I think these are yours."
shot(192,time="dawn",actors=[{"id":"stone","pos":[-1.2,-2.6],"rot":180,"faceAt":[[0,"neutral"],[1.0,"happy"]],"anim":"offer","talk":True}],props=[stone_yard(),P("flower",-0.78,1.1,-3.45,h=0.45,size=1.0,color="#ffd23a",center="#c98a1a",face=[1.6,-5.4])],lanterns={"*":"on"},
     cam={"on":"stone","shot":"close","angle":12,"push":1})
# 199 "And I think I know why."
shot(199,time="dawn",actors=[{"id":"stone","pos":[-1.2,-2.6],"rot":180,"face":"smug","anim":"idle","talk":True}],props=[stone_yard(face=[-1.2,-2.6])],lanterns={"*":"on"},
     cam={"on":"stone","shot":"extreme","angle":0,"push":1})
for s in S:
    if s.get("dings",1) is None: s.pop("dings")
story={"title":"Laughing Grows Flowers 🌼","time":"day","tail":1.8,"cast":cast,"world":world,"shots":S}
json.dump(story,open(sys.argv[1] if len(sys.argv)>1 else "story.json","w"),indent=1,ensure_ascii=False)
print(len(S),"shots")
