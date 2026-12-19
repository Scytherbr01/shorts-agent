import json, sys
cast={
 "me":{"shirt":"#2fb0a8","pants":"#2b3a55","hair":"short","hairColor":"#6b3f1f","freckles":True,"scale":0.85},
 "juniper":{"skin":"#f6d5b5","shirt":"#f2a7c3","pants":"#f4efe4","hair":"pigtails","hairColor":"#e8b84a","blush":True,"scale":0.85},
 "grubb":{"skin":"#e8b98f","shirt":"#7a5a8a","pants":"#3a2e26","hair":"bun","hairColor":"#bdbdbd","apron":True,"glasses":True,"scale":0.95},
 "brass":{"skin":"#f2c79b","shirt":"#f4f4f4","pants":"#222222","hair":"short","hairColor":"#4a3020","hat":"top","vest":"#d4a82a","mustache":True,"scale":1.05},
 "kid1":{"skin":"#8d5a3a","shirt":"#ffd34a","pants":"#2b3a55","hair":"curly","hairColor":"#1d1a1a","scale":0.8},
 "dog":{"kind":"dog","fur":"#f2e6cf","spot":"#c9a36b"},
}
poor_n=[("grubb",-6),("p2",-15),("p3",-24),("p4",-33)]
poor_s=[("p5",-6),("p6",-15),("p7",-24)]
rich_n=[("brass",6),("r2",15),("r3",24),("r4",33)]
rich_s=[("r5",6),("r6",15),("r7",24)]
houses=[]
pc=["#8f8f99","#7d7468","#9c8b78","#857a6e"]; rc=["#f0d9a0","#f4c2cf","#bfe3f0","#d9f0c2"]
for i,(hid,x) in enumerate(poor_n): houses.append({"id":hid,"x":x,"side":"n","color":pc[i%4],"roof":"#4a4a4a","doorColor":"#5a4a3a"})
for i,(hid,x) in enumerate(poor_s): houses.append({"id":hid,"x":x,"side":"s","color":pc[(i+2)%4],"roof":"#4a4a4a","doorColor":"#5a4a3a"})
for i,(hid,x) in enumerate(rich_n): houses.append({"id":hid,"x":x,"side":"n","color":rc[i%4],"roof":"#e0b43a","doorColor":"#c9a13b"})
for i,(hid,x) in enumerate(rich_s): houses.append({"id":hid,"x":x,"side":"s","color":rc[(i+2)%4],"roof":"#e0b43a","doorColor":"#c9a13b"})
for h in houses:
    if h["id"]=="brass": h.update(h=6.2,color="#f6e7b8",windows=[1.6])
world={"houses":houses,"tower":[47,0],"trees":[[-42,-11],[42,-11],[-40,11],[40,11]]}
S=[]
def shot(at, wh=10, hTo=None, crack=False, growDur=1.2, growStart=0.2, ww=70, **k):
    k["at"]=at
    if not k.get("set"):
        w={"type":"bigwall","pos":[0,0,0],"rot":90,"w":ww,"h":wh}
        if hTo is not None: w.update(hTo=hTo,growDur=growDur,growStart=growStart)
        if crack: w["crack"]=[0,0.7]
        k["props"]=[w]+k.get("props",[])
    S.append(k)
def P(t,x,y,z,**o): d={"type":t,"pos":[x,y,z]}; d.update(o); return d
TALL=18

# 0 In this world,
shot(0, cam={"pos":[-12,30,30],"to":[-10,27,27],"look":[2,0,-2],"fov":55})
# 3 a giant wall cuts our town right in half.
shot(3, cam={"pos":[-12,1.4,2.5],"to":[-9,1.6,2.0],"look":[0,5,0],"lookTo":[0,8,0],"fov":55})
# 12 On the sunny side, the roofs are gold
shot(12, cam={"pos":[9,2.4,3.5],"to":[12,2.6,3.5],"look":[15,4.5,-7],"fov":55})
# 20 and kids eat cake for breakfast.
shot(20, actors=[{"id":"kid1","pos":[15,-4.6],"rot":0,"face":"grin","anim":"hold","hold":"slice"}],
     props=[P("crate",16.2,0,-4.2),P("cake",16.2,0.9,-4.2)], cam={"on":"kid1","shot":"medium","angle":12,"push":1})
# 26 On our side, the roofs leak
shot(26, weather=[{"type":"rain","center":[-15,-6],"spread":[14,5],"top":11,"n":900}],
     cam={"pos":[-11,2.2,3.5],"to":[-13,2.4,3.5],"look":[-16,3.8,-7],"fov":55})
# 32 and dinner is mostly soup.
shot(32, set="kitchen", time="day", props=[P("bowl",-0.2,1.6,-0.45,interior=True)],
     actors=[{"id":"me","pos":[0,-1.3],"rot":0,"face":"sad","anim":"idle"}],
     cam={"pos":[0,2.6,3.6],"to":[0,2.4,3.0],"look":[0,1.7,-0.8],"fov":52})
# 37 Old Mrs Grubb says the sunny side is full of snobs.
shot(37, actors=[{"id":"grubb","pos":[-6,-3.5],"rot":60,"face":"angry","anim":"point","talk":True}], cam={"on":"grubb","shot":"medium","angle":0,"push":1})
# 48 Fancy Mr Brass says our side smells like old socks.
shot(48, actors=[{"id":"brass","pos":[6,-3.5],"rot":-60,"face":"smug","anim":"cross","talk":True}], cam={"on":"brass","shot":"medium","angle":0,"push":1})
# 58 There's only one rule.
shot(58, ww=20, actors=[{"id":"grubb","pos":[-1.6,8.6],"rot":60,"face":"angry","anim":"cross"},{"id":"brass","pos":[1.6,8.6],"rot":-60,"face":"angry","anim":"cross"}],
     cam={"pos":[0,2.4,17],"to":[0,2.3,16],"look":[0,1.7,8.6],"fov":55})
# 62 Never talk to anyone on the other side.
shot(62, ww=20, actors=[{"id":"me","pos":[-1.4,8.6],"rot":50,"face":"worried","anim":"idle"},{"id":"juniper","pos":[1.4,8.6],"rot":-50,"face":"worried","anim":"idle"}],
     cam={"pos":[0,1.8,15],"to":[0,1.7,14.2],"look":[0,1.4,8.6],"fov":55})
# 70 Here's the weird part.
shot(70, cam={"pos":[-6,1.2,4],"to":[-5,1.2,3.6],"look":[0,2,0],"lookTo":[0,10,0],"fov":55})
# 74 Every time someone says something mean about the other side,
shot(74, actors=[{"id":"grubb","pos":[-2.4,-1],"rot":90,"face":"angry","anim":"point","talk":True,"steam":True}], cam={"on":"grubb","shot":"close","angle":30,"push":1})
# 84 the wall grows a brick taller.
shot(84, hTo=11.2, cam={"pos":[-6,1.5,6],"to":[-5.6,1.5,5.6],"look":[0,9,0],"fov":55})
# 90 When Mrs Grubb yelled at it last week,
shot(90, wh=11.2, actors=[{"id":"grubb","pos":[-4.0,-1],"rot":20,"face":"angry","anim":"armsUp","talk":True,"steam":True}], cam={"pos":[-2.6,2.0,2.6],"to":[-2.7,1.9,2.2],"look":[-4,1.7,-1],"fov":55,"shake":1})
# 98 it grew so tall it blocked out the sun.
shot(98, wh=11.2, hTo=TALL, growDur=2.0, actors=[{"id":"grubb","pos":[-4,-1],"rot":60,"face":"shocked","anim":"scared","headUp":30}],
     cam={"pos":[-12,1.6,2.5],"to":[-13,1.6,3],"look":[0,8,0],"lookTo":[0,10,0],"fov":55})
# 107 Now her tomatoes won't grow.
shot(107, wh=TALL, time="dusk", actors=[{"id":"grubb","pos":[-6,-4.6],"rot":0,"face":"sad","anim":"shrug"}],
     props=[P("crate",-4.6,0,-4.0)]+[P("ball",-4.9+i*0.3,0.9,-4.0,r=0.11,color="#7aa84f") for i in range(3)],
     cam={"pos":[-5.3,2.0,-0.6],"to":[-5.3,1.9,-1.2],"look":[-5.3,1.3,-4.3],"fov":55})
# 112 Me?
shot(112, wh=TALL, actors=[{"id":"me","pos":[-9,-4.6],"rot":0,"face":"happy","anim":"wave"}], cam={"on":"me","shot":"close","angle":0,"push":1})
# 113 I found a tiny crack at the bottom of the wall.
shot(113, wh=TALL, crack=True, actors=[{"id":"me","pos":[-2.3,0.2],"rot":90,"face":"surprised","anim":"point","headTo":[0,0]}],
     cam={"pos":[-1.0,1.7,-2.6],"to":[-1.0,1.6,-2.3],"look":[-1.5,0.9,0.1],"fov":58})
# 124 And one morning, a note came through it.
shot(124, wh=TALL, crack=True, time="dawn", props=[P("note",0.6,0.7,0,to=[-1.4,0.04,0.2],moveStart=0.3,moveDur=1.3)],
     cam={"pos":[-2.8,1.0,1.9],"to":[-2.6,0.9,1.7],"look":[-0.8,0.5,0],"fov":52})
# 132 It said, "Hi.
shot(132, wh=TALL, crack=True, time="dawn", actors=[{"id":"me","pos":[-1.8,0.6],"rot":20,"faceAt":[[0,"surprised"],[0.5,"happy"]],"anim":"hold","hold":"note"}],
     cam={"on":"me","shot":"close","angle":0,"push":1})
# 135 Do you like dogs?"
shot(135, wh=TALL, crack=True, actors=[{"id":"dog","pos":[1.4,0.1],"rot":-90,"anim":"sniff"}],
     cam={"pos":[3.4,1.2,2.2],"to":[3.1,1.1,2.0],"look":[1.0,0.6,0],"fov":52})
# 139 Her name was Juniper,
shot(139, wh=TALL, crack=True, actors=[{"id":"juniper","pos":[1.6,0.4],"rot":-60,"face":"happy","anim":"wave","hold":"note"},{"id":"dog","pos":[2.4,1.2],"rot":-60,"anim":"wag"}],
     cam={"on":"juniper","shot":"close","angle":15,"push":1})
# 143 and she lived on the sunny side.
shot(143, wh=TALL, actors=[{"id":"juniper","pos":[6.6,-4.4],"rot":0,"face":"grin","anim":"wave"}],
     cam={"pos":[7.8,2.4,4.2],"to":[7.4,2.4,3.6],"look":[6.4,2.8,-6],"fov":55})
# 150 We traded notes every day,
shot(150, wh=TALL, crack=True, actors=[{"id":"me","pos":[-1.2,0.4],"rot":90,"face":"happy","anim":"lean"},{"id":"juniper","pos":[1.2,0.4],"rot":-90,"face":"happy","anim":"lean"}],
     props=[P("note",-1.0,0.04,0.1,to=[1.0,0.04,0.1],moveDur=0.9),P("note",1.0,0.04,-0.1,to=[-1.0,0.04,-0.1],moveStart=1.0,moveDur=0.9)],
     cam={"pos":[0,4.5,4.8],"to":[0,4.3,4.4],"look":[0,0.6,0],"fov":58})
# 156 about dogs,
shot(156, wh=TALL, actors=[{"id":"juniper","pos":[2.0,0.6],"rot":-40,"face":"grin","anim":"cheer"},{"id":"dog","pos":[2.6,1.6],"rot":-90,"anim":"wag"}], cam={"on":"juniper","shot":"medium","angle":10})
# 158 and soup,
shot(158, set="kitchen", time="day", props=[P("bowl",-0.2,1.6,-0.45,interior=True)], actors=[{"id":"me","pos":[0,-1.3],"rot":0,"face":"grin","anim":"hold","hold":"note"}], cam={"on":"me","shot":"close","angle":0})
# 160 and cake.
shot(160, wh=TALL, crack=True, props=[P("crate",1.6,0,1.2),P("cake",1.6,0.9,1.2)], actors=[{"id":"juniper","pos":[1.9,0.0],"rot":-60,"face":"happy","anim":"offer","hold":"slice"}],
     cam={"pos":[3.6,1.9,3.6],"to":[3.4,1.8,3.2],"look":[1.8,1.3,0.6],"fov":55})
# 161 And here's the thing nobody knew.
shot(161, wh=TALL, crack=True, time="dusk", lanterns={"*":"on"}, actors=[{"id":"me","pos":[-2.2,1.2],"rot":40,"face":"smug","anim":"lean","talk":True}], cam={"on":"me","shot":"close","angle":0,"push":1})
# 167 Every nice note made the wall shrink.
shot(167, wh=TALL, hTo=12, growDur=2.0, crack=True, cam={"pos":[-12,1.6,2.5],"to":[-11,1.6,2.5],"look":[0,8,0],"lookTo":[0,6,0],"fov":55})
# 174 One brick at a time.
shot(174, wh=12, hTo=9, crack=True, growDur=1.0, props=[P("note",-1.0,0.04,0.1,to=[1.0,0.04,0.1],moveDur=0.8)],
     cam={"pos":[-6,2,5],"to":[-5.6,2,4.6],"look":[0,6,0],"lookTo":[0,5,0],"fov":55})
# 179 Last night, it was finally short enough to see over.
N=dict(wh=2.2, crack=True, time="night", lanterns={"*":"on"})
shot(179, **N, actors=[{"id":"me","pos":[-2.2,0.8],"rot":30,"face":"surprised","anim":"idle","headUp":15}],
     cam={"pos":[-1.4,1.8,3.8],"to":[-1.4,1.8,3.4],"look":[-1.8,1.5,0.4],"fov":55})
# 189 I climbed up on a crate,
shot(189, **N, props=[P("crate",-1.4,0,0.2)], actors=[{"id":"me","pos":[-1.4,0.2],"y":0.9,"rot":45,"face":"happy","anim":"idle"}],
     cam={"pos":[-1.6,2.3,4.6],"to":[-1.6,2.2,4.0],"look":[-1.2,1.9,0],"fov":55})
JC=[P("crate",1.8,0,0.2)]
JUN=lambda **o: dict({"id":"juniper","pos":[1.8,0.2],"y":0.9,"rot":-90,"face":"happy","anim":"idle"},**o)
# 196 and I saw Juniper for the first time.
shot(196, **N, props=[P("crate",-1.4,0,0.2)]+JC, actors=[{"id":"me","pos":[-1.4,0.2],"y":0.9,"rot":90,"face":"surprised"},JUN()],
     cam={"pos":[-3.4,3.8,1.2],"to":[-3.0,3.7,1.0],"look":[1.6,2.6,0],"fov":52})
# 203 She was waving at me.
shot(203, **N, props=JC, actors=[JUN(face="grin",anim="wave")],
     cam={"pos":[-1.0,3.3,0.3],"to":[-0.6,3.2,0.3],"look":[1.8,2.6,0.2],"fov":52})
# 208 Right next to her dad.
shot(208, **N, props=JC, actors=[JUN(face="grin",anim="wave"),{"id":"brass","pos":[3.0,-1.3],"rot":-70,"face":"neutral","anim":"hips"}],
     cam={"pos":[-2.4,3.9,-0.4],"to":[-2.1,3.8,-0.3],"look":[2.4,2.6,-0.2],"fov":55})
# 213 Fancy Mr Brass.
shot(213, **N, actors=[{"id":"brass","pos":[3.6,-0.8],"rot":-80,"faceAt":[[0,"neutral"],[0.6,"suspicious"]],"anim":"cross"}],
     cam={"on":"brass","shot":"close","angle":0,"push":1,"shake":1})
# 216 And this morning, there was a new note in the crack.
shot(216, wh=2.2, crack=True, time="dawn", props=[P("note",-0.85,0.62,0,rot=90)], actors=[{"id":"me","pos":[-4.2,0.6],"walkTo":[-2.0,0.4],"walkDur":1.6,"face":"surprised","endRot":90}],
     cam={"pos":[-1.3,1.1,2.2],"to":[-1.2,1.0,1.9],"look":[-0.8,0.65,0],"fov":55})
# 227 It wasn't from Juniper.
shot(227, wh=2.2, crack=True, time="dawn", actors=[{"id":"me","pos":[-1.8,0.6],"rot":20,"faceAt":[[0,"surprised"],[0.8,"shocked"]],"anim":"hold","hold":"note"}],
     cam={"on":"me","shot":"extreme","angle":0,"push":1,"shake":2})
story={"title":"The Wall 🧱","time":"day","tail":1.6,"cast":cast,"world":world,"shots":S}
json.dump(story,open(sys.argv[1] if len(sys.argv)>1 else "story.json","w"),indent=1,ensure_ascii=False)
print(len(S),"shots")
