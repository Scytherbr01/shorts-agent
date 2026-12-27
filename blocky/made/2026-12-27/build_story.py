import json, sys
# Pets Talk on Your Birthday: on your birthday you hear your pet's thoughts (prop "bubble" = thought/speech bubble; dogs take talk:true).
cast={
 "me":{"shirt":"#3b8be0","pants":"#2b3a55","hair":"spiky","hairColor":"#6b3f1f","freckles":True,"scale":0.85},
 "biscuit":{"kind":"dog","fur":"#e0b060","spot":"#b07a35","scale":1.0},
 "bram":{"skin":"#f2c79b","shirt":"#f4efe6","pants":"#3a2e26","hair":"short","hairColor":"#3a2a1a","hat":"baker","apron":True,"mustache":True},
 "bdog":{"kind":"dog","fur":"#f2f2f2","spot":"#2a2a2a","scale":1.0},
 "lulu":{"skin":"#8d5a3a","shirt":"#e05a9a","pants":"#2b3a55","hair":"pigtails","hairColor":"#1d1a1a","scale":0.85},
 "pup":{"kind":"dog","fur":"#8a5a3a","spot":"#5a3520","scale":0.62},
 "finn":{"skin":"#f6d5b5","shirt":"#5b8a4a","pants":"#444","hair":"short","hairColor":"#d6d6d6","glasses":True,"mustache":True,"vest":True},
 "fdog":{"kind":"dog","fur":"#8f8f99","spot":"#5f5f69","scale":1.1},
 "mom":{"skin":"#f2c79b","shirt":"#e8413b","pants":"#2b3a55","hair":"long","hairColor":"#6b3f1f"},
 "k1":{"skin":"#f6d5b5","shirt":"#f2c037","hair":"curly","hairColor":"#c0703a","scale":0.85},
 "k2":{"skin":"#a8693f","shirt":"#4cbf4f","hair":"short","hairColor":"#1d1a1a","scale":0.85},
 "k3":{"skin":"#e8b98f","shirt":"#f28c2a","hair":"long","hairColor":"#8a4a2a","scale":0.85},
}
DOGS=[("d1","#f2f2f2","#2a2a2a",1.0),("d2","#8a5a3a","#5a3520",0.75),("d3","#8f8f99","#5f5f69",1.1),("d4","#1d1a1a","#3a3a3a",0.9),("d5","#c98b52","#8a5a2b",0.8),("d6","#f4e1b0","#d9b070",1.0)]
for i,f,sp,sc in DOGS: cast[i]={"kind":"dog","fur":f,"spot":sp,"scale":sc}
H=[]
def h(id,x,side,color,**o): d={"id":id,"x":x,"side":side,"color":color}; d.update(o); H.append(d)
h("home",0,"n","#6fa8c8",doorColor="#c0392b",roof="#3d4a5a")
h("finn",9,"n","#b9a47e",doorColor="#2f5d8a"); h("n3",-9,"n","#c98b52"); h("n4",18,"n","#d9c27a"); h("n5",-18,"n","#c46a4a")
h("bakery",-9,"s","#e8c9a0",sign="BAKERY",awning="#c0392b",counter=True)
h("lulu",0,"s","#b35a3c"); h("s3",9,"s","#a6784c"); h("s4",18,"s","#9c6b4e"); h("s5",-18,"s","#8f8f99")
TX=-32
world={"houses":H,"tower":[TX,0,90],"trees":[[-27,-9],[-27,9],[26,-10],[26,10]]}
S=[]
def shot(at,**k): k["at"]=at; S.append(k)
def P(t,x,y,z,**o): d={"type":t,"pos":[x,y,z]}; d.update(o); return d
def B(x,y,z,text="",**o): return P("bubble",x,y,z,text=text,**o)
K=dict(set="kitchen"); BR=dict(set="bedroom")
NIGHT=dict(time="night",lanterns={"*":"on"})
CAKE=P("cake",0,1.62,0.1,interior=True)

# 0 In this world, on your birthday,
shot(0,actors=[{"id":"me","pos":[-0.6,-3.6],"rot":20,"face":"happy","anim":"wave"},{"id":"biscuit","pos":[0.6,-3.4],"rot":-20,"anim":"wag"}],
     props=[B(0.7,2.1,-3.4,"BALL?",size=1.1,popAt=1.0)],
     cam={"pos":[0,1.9,1.8],"to":[0,1.9,1.4],"look":[0.1,1.2,-3.6],"fov":55})
# 6 you can hear what your pet is thinking.
shot(6,actors=[{"id":"biscuit","pos":[0,-3.4],"rot":0,"anim":"tilt"}],props=[B(0.55,2.0,-3.2,"SNACK?",size=1.4,popAt=0.3)],
     cam={"pos":[0,1.3,0.2],"to":[0,1.3,-0.2],"look":[0.2,1.3,-3.4],"fov":55})
# 14 Just for one day, every single year.
shot(14,**K,props=[P("cake",0,1.62,0.1,interior=True)],actors=[{"id":"me","pos":[-0.9,1.4],"rot":20,"face":"grin","anim":"cheer"},{"id":"biscuit","pos":[1.0,1.5],"rot":-30,"anim":"wag"}],
     cam={"pos":[0,2.6,7.0],"to":[0,2.5,6.6],"look":[0,1.4,0.8],"fov":60})
# 21 Baker Bram's dog told him
shot(21,actors=[{"id":"bram","pos":[-9.6,4.6],"rot":160,"face":"happy","anim":"offer","hold":{"type":"bread","n":2}},{"id":"bdog","pos":[-8.3,4.2],"rot":-150,"anim":"sit"}],
     props=[B(-8.5,2.2,4.0,"...",size=1.0,popAt=0.6)],
     cam={"pos":[-9.0,2.2,-0.8],"to":[-9.0,2.2,-0.4],"look":[-8.9,1.5,4.4],"fov":58})
# 27 his bread tastes like old socks.
shot(27,actors=[{"id":"bram","pos":[-9.6,4.6],"rot":160,"faceAt":[[0,"happy"],[0.7,"shocked"]],"anim":"hold","hold":{"type":"bread","n":1}},{"id":"bdog","pos":[-8.3,4.2],"rot":-150,"anim":"sit","talk":False}],
     props=[B(-8.6,2.3,4.0,"OLD SOCKS",size=1.2,popAt=0.1)],
     cam={"pos":[-8.8,1.9,0.0],"to":[-8.8,1.9,0.4],"look":[-8.8,1.6,4.4],"fov":60})
# 32 Lulu's puppy admitted
shot(32,actors=[{"id":"lulu","pos":[-0.8,4.4],"rot":200,"face":"happy","anim":"hold","hold":"note"},{"id":"pup","pos":[0.5,4.0],"rot":-160,"anim":"wag"}],
     props=[B(0.15,1.7,3.9,"IT WAS ME",size=1.1,popAt=0.5)],
     cam={"pos":[0,1.7,-0.6],"to":[0,1.7,-0.2],"look":[0,1.1,4.2],"fov":58})
# 40 keeps eating her homework.
shot(40,actors=[{"id":"pup","pos":[0.3,3.8],"rot":-170,"anim":"wag","hold":"note"},{"id":"lulu","pos":[-0.8,4.5],"rot":160,"face":"shocked","anim":"scared"}],
     props=[P("note",0.6,0.0,3.2,rot=20),P("note",-0.2,0.0,3.0,rot=-30)],
     cam={"pos":[0.2,1.4,0.4],"to":[0.2,1.4,0.7],"look":[0,1.0,4.0],"fov":60})
# 43 Old Mister Finn's dog said his singing in the shower
shot(43,actors=[{"id":"finn","pos":[8.3,-4.6],"rot":10,"face":"happy","anim":"armsUp","talk":True},{"id":"fdog","pos":[9.8,-4.2],"rot":-60,"anim":"sit"}],
     cam={"pos":[9.2,2.2,0.8],"to":[9.2,2.2,0.4],"look":[9.2,1.4,-4.4],"fov":58})
# 53 is the worst sound on Earth.
shot(53,actors=[{"id":"fdog","pos":[9.8,-4.2],"rot":-20,"anim":"sit"},{"id":"finn","pos":[8.3,-4.6],"rot":10,"face":"happy","anim":"armsUp"}],
     props=[B(10.1,2.2,-4.0,"PLEASE STOP",size=1.2,popAt=0.0)],
     cam={"pos":[9.7,1.7,0.2],"to":[9.7,1.7,-0.2],"look":[9.6,1.5,-4.2],"fov":58})
# 59 Everybody gets a little embarrassed.
shot(59,actors=[{"id":"bram","pos":[-1.5,1],"rot":15,"face":"worried","anim":"facepalm"},{"id":"lulu","pos":[0,1.2],"rot":0,"face":"worried","anim":"nervous"},
                {"id":"finn","pos":[1.5,1],"rot":-15,"face":"sad","anim":"shrug"},{"id":"bdog","pos":[-1.2,2.4],"rot":10,"anim":"wag"},{"id":"fdog","pos":[1.3,2.4],"rot":-10,"anim":"wag"}],
     cam={"pos":[0,2.2,5.8],"to":[0,2.2,5.4],"look":[0,1.3,1],"fov":66})
# 64 But everybody loves their birthday.
shot(64,props=[P("cake",0,0,1.2)],actors=[{"id":"lulu","pos":[0,0.2],"rot":0,"face":"grin","anim":"cheer"},{"id":"pup","pos":[1.0,1.6],"rot":-20,"anim":"wiggle"}],
     crowd={"n":10,"center":[0,-1.6],"spread":[3.4,0.9],"faces":["happy","grin"],"anims":["cheer","wave","dance"],"look":[0,1.2],"seed":5},
     cam={"pos":[0,2.4,6.4],"to":[0,2.3,6.0],"look":[0,1.3,0.2],"fov":58})
# 69 There's only one rule.
shot(69,actors=[{"id":"me","pos":[-1.2,-4.6],"rot":0,"face":"neutral","anim":"pointUp","talk":True}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 73 Whatever your pet tells you, you keep it a secret.
shot(73,actors=[{"id":"me","pos":[-0.7,-4.0],"rot":25,"face":"smug","anim":"think","talk":True},{"id":"biscuit","pos":[0.6,-3.8],"rot":-25,"anim":"wag"}],
     cam={"pos":[0,1.6,0.4],"to":[0,1.6,0.0],"look":[0,1.1,-4.0],"fov":52})
# 83 Forever.
shot(83,actors=[{"id":"bram","pos":[-9.4,4.6],"rot":150,"face":"suspicious","anim":"cross"},{"id":"bdog","pos":[-8.3,4.2],"rot":-150,"anim":"sit"}],
     cam={"pos":[-8.8,2.4,0.2],"to":[-8.8,2.4,0.6],"look":[-8.9,1.9,4.4],"fov":58})
# 84 Here's the weird part.
shot(84,actors=[{"id":"me","pos":[-1.2,-4.6],"rot":0,"face":"suspicious","anim":"lean","talk":True}],cam={"on":"me","shot":"close","angle":20,"push":1})
# 88 Every pet in town says the same thing at the end of the day.
shot(88,time="dusk",lanterns={"*":"on"},actors=[{"id":"bdog","pos":[-1.4,-3.2],"rot":15,"anim":"sit"},{"id":"fdog","pos":[1.4,-3.2],"rot":-15,"anim":"sit"},{"id":"pup","pos":[0,-2.4],"rot":0,"anim":"sit"}],
     props=[B(-1.4,2.0,-3.1,"...",size=0.8,popAt=0.2),B(0.1,1.5,-2.3,"...",size=0.7,popAt=0.6),B(1.5,2.1,-3.1,"...",size=0.8,popAt=1.0)],
     cam={"pos":[0,1.8,1.6],"to":[0,1.8,1.2],"look":[0,1.1,-3],"fov":62})
# 102 "Is the kid ready yet?"
shot(102,time="dusk",lanterns={"*":"on"},actors=[{"id":"fdog","pos":[0,-3.2],"rot":0,"anim":"sit","talk":True}],props=[B(0.45,2.25,-3.0,"KID READY?",size=1.25,popAt=0.0,speech=True)],
     cam={"pos":[0,1.5,0.2],"to":[0,1.5,-0.2],"look":[0.1,1.5,-3.2],"fov":58})
# 107 Nobody knows which kid.
shot(107,time="dusk",lanterns={"*":"on"},actors=[{"id":"k1","pos":[-1.4,1],"rot":15,"face":"suspicious","anim":"lookAround"},{"id":"k2","pos":[0,1.3],"rot":0,"face":"worried","anim":"shrug"},
                {"id":"k3","pos":[1.4,1],"rot":-15,"face":"suspicious","anim":"lookAround"}],
     cam={"pos":[0,1.7,6.0],"to":[0,1.7,5.6],"look":[0,1.2,1],"fov":56})
# 111 Me?
shot(111,actors=[{"id":"me","pos":[0.4,-4.4],"rot":0,"face":"happy","anim":"wave"}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 112 Today is my birthday.
shot(112,**K,props=[CAKE],actors=[{"id":"me","pos":[0,1.4],"rot":0,"face":"grin","anim":"cheer"}],
     cam={"pos":[0,2.2,5.6],"to":[0,2.1,5.0],"look":[0,1.6,0.6],"fov":55})
# 116 My dog Biscuit has been my best friend since I was four.
shot(116,actors=[{"id":"me","pos":[-0.6,-3.8],"rot":30,"face":"happy","anim":"hold","hold":"ball"},{"id":"biscuit","pos":[0.6,-3.6],"rot":-40,"anim":"wag"}],
     cam={"pos":[0,1.5,0.6],"to":[0,1.5,0.2],"look":[0,1.0,-3.8],"fov":52,"orbit":8})
# 128 I waited all morning to hear his voice.
shot(128,time="dawn",actors=[{"id":"me","pos":[-0.6,-3.8],"rot":60,"face":"neutral","anim":"sit","y":0.0},{"id":"biscuit","pos":[0.7,-3.6],"rot":-70,"anim":"sit"}],
     props=[P("bench",-0.5,0,-4.2)],
     cam={"pos":[0,1.4,0.4],"to":[0,1.4,0.0],"look":[0,0.9,-3.8],"fov":52})
# 136 Nothing.
shot(136,time="dawn",actors=[{"id":"biscuit","pos":[0.7,-3.6],"rot":-10,"anim":"tilt"}],cam={"pos":[0.8,1.2,-0.6],"to":[0.8,1.2,-0.9],"look":[0.7,0.9,-3.6],"fov":55})
# 137 I gave him a slice of my cake.
shot(137,**K,props=[CAKE],actors=[{"id":"me","pos":[-0.7,2.2],"rot":60,"face":"happy","anim":"offer","hold":"slice"},{"id":"biscuit","pos":[0.6,2.4],"rot":-80,"anim":"wag"}],
     cam={"pos":[0,2.0,6.6],"to":[0,2.0,6.2],"look":[0,1.3,2.2],"fov":56})
# 145 Nothing.
shot(145,**K,props=[P("plate",0.3,0.02,3.2,interior=True),P("crumbs",0.3,0.05,3.2,interior=True)],actors=[{"id":"biscuit","pos":[0.3,2.4],"rot":0,"anim":"idle","crumbs":True}],
     cam={"pos":[0.3,1.0,5.6],"to":[0.3,1.0,5.3],"look":[0.3,0.8,2.6],"fov":50})
# 146 I gave him the whole cake, with the frosting.
shot(146,**K,props=[P("cake",0.3,0,3.4,interior=True)],actors=[{"id":"biscuit","pos":[0.3,2.4],"rot":0,"anim":"sniff"},{"id":"me","pos":[-1.0,3.0],"rot":70,"face":"grin","anim":"armsUp"}],
     cam={"pos":[0,2.0,7.0],"to":[0,2.0,6.6],"look":[-0.3,1.2,2.8],"fov":58})
# 155 Still nothing.
shot(155,**K,actors=[{"id":"me","pos":[-0.6,2.6],"rot":10,"face":"sad","anim":"shrug"},{"id":"biscuit","pos":[0.7,2.8],"rot":-20,"anim":"idle","crumbs":True}],
     cam={"pos":[0,1.9,6.4],"to":[0,1.9,6.0],"look":[0,1.3,2.6],"fov":54})
# 157 Mom said maybe Biscuit is just a quiet dog.
shot(157,**K,actors=[{"id":"mom","pos":[0.8,1.8],"rot":-35,"face":"happy","anim":"shrug","talk":True},{"id":"me","pos":[-0.8,2.2],"rot":35,"face":"sad","anim":"idle"},{"id":"biscuit","pos":[0,3.2],"rot":0,"anim":"tilt"}],
     cam={"pos":[0,2.2,7.4],"to":[0,2.1,7.0],"look":[0,1.4,2.2],"fov":52})
# 166 Then, at one minute to midnight,
shot(166,**NIGHT,clock=11.983,cam={"pos":[TX+9,11.5,0],"to":[TX+8,11.5,0],"look":[TX,11.5,0],"fov":40})
BED=[P("bed",-2.6,0,-2.8,interior=True,color="#3b8be0"),P("clock",2.2,0,-3.9,interior=True)]
DOGB=dict(id="biscuit",pos=[0.4,-1.0],rot=0,anim="sit")
# 172 he finally looked up at me.
shot(172,**BR,time="night",props=BED,actors=[dict(DOGB,headUp=35),{"id":"me","pos":[-0.2,0.9],"rot":170,"face":"surprised","anim":"idle"}],
     cam={"pos":[1.5,1.7,1.5],"to":[1.4,1.65,1.3],"look":[0.3,0.8,-0.8],"fov":52})
# 178 And he didn't speak inside my head.
shot(178,**BR,time="night",props=BED,actors=[{"id":"me","pos":[-0.2,0.9],"rot":180,"face":"surprised","anim":"idle","headUp":-15}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 185 He spoke out loud.
shot(185,**BR,time="night",props=BED,actors=[dict(DOGB,headUp=30,talk=True),{"id":"me","pos":[-0.2,0.9],"rot":175,"face":"shocked","anim":"scared"}],
     cam={"pos":[4.6,1.5,0.0],"to":[4.2,1.5,0.0],"look":[0.1,0.9,-0.05],"fov":58})
# 189 "Happy birthday, kid," he said.
shot(189,**BR,time="night",props=BED+[B(0.9,1.85,-0.9,"HAPPY BIRTHDAY!",size=1.1,popAt=0.0,speech=True,interior=True)],actors=[dict(DOGB,talk=True,headUp=15)],
     cam={"pos":[0.6,1.3,2.0],"to":[0.6,1.3,1.7],"look":[0.6,1.2,-1.0],"fov":58})
# 194 "You're ready."
shot(194,**BR,time="night",props=BED+[B(0.75,1.75,-0.9,"YOU'RE READY.",size=1.0,popAt=0.0,speech=True,interior=True)],actors=[dict(DOGB,talk=True,headUp=15)],
     cam={"pos":[0.5,1.15,1.2],"to":[0.5,1.15,0.9],"look":[0.55,1.15,-1.0],"fov":58,"shake":0.4})
# 196 Outside my window, every dog on our street was sitting in a line,
LINE=[{"id":i,"pos":[-2.0+k*0.8,-0.2],"rot":180,"anim":"sit"} for k,(i,_,_,_) in enumerate(DOGS)]
POSTS=[P("lanternPost",-2.9,0,0.9),P("lanternPost",2.4,0,0.9),P("lanternPost",-0.3,0,1.4)]
shot(196,**NIGHT,props=POSTS,actors=LINE,cam={"pos":[0.2,3.0,-5.6],"to":[0.0,2.8,-5.2],"look":[0,0.5,-0.2],"fov":60})
# 209 staring up at me.
shot(209,**NIGHT,actors=[dict(a,headUp=30) for a in LINE],props=POSTS,cam={"pos":[0,3.4,-5.4],"to":[0,3.2,-5.0],"look":[0,0.7,-0.2],"fov":38})
# 213 And all of them were wagging their tails.
shot(213,**NIGHT,actors=[dict(a,anim="wag",rot=170 if k%2 else 190) for k,a in enumerate(LINE)],props=POSTS,
     cam={"pos":[1.8,2.4,-4.8],"to":[-1.8,2.4,-4.8],"look":[0,0.5,-0.2],"fov":60})
story={"title":"Pets Talk on Your Birthday 🐶","time":"day","tail":1.6,"cast":cast,"world":world,"shots":S}
json.dump(story,open(sys.argv[1] if len(sys.argv)>1 else "story.json","w"),indent=1,ensure_ascii=False)
print(len(S),"shots")
