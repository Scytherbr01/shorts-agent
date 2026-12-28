import json, sys
# Snow Falls on Sad Houses: when someone is sad, snow falls only on their house.
# New renderer feature: per shot "snowRoofs": {houseId: amount 0..1.6 | {amt, to, start, dur}} (snow cap on roof + drifts).
cast={
 "me":{"shirt":"#2fb0a8","pants":"#2b3a55","hair":"short","hairColor":"#6b3f1f","freckles":True,"scale":0.85},
 "pepper":{"kind":"dog","fur":"#2e2b2b","spot":"#f2f2f2","scale":0.9},
 "rex":{"kind":"dog","fur":"#c98b52","spot":"#8a5a2b","scale":1.0},
 "bram":{"skin":"#f2c79b","shirt":"#f4efe6","pants":"#3a2e26","hair":"short","hairColor":"#3a2a1a","hat":"baker","apron":True,"mustache":True},
 "lulu":{"skin":"#8d5a3a","shirt":"#e05a9a","pants":"#2b3a55","hair":"pigtails","hairColor":"#1d1a1a","scale":0.85},
 "finn":{"skin":"#f6d5b5","shirt":"#5b8a4a","pants":"#444","hair":"short","hairColor":"#e6e6e6","glasses":True,"mustache":True,"vest":True},
 "mom":{"skin":"#f2c79b","shirt":"#e8413b","pants":"#2b3a55","hair":"long","hairColor":"#6b3f1f"},
 "k1":{"skin":"#f6d5b5","shirt":"#f2c037","hair":"curly","hairColor":"#c0703a","scale":0.85},
 "k2":{"skin":"#a8693f","shirt":"#4cbf4f","hair":"short","hairColor":"#1d1a1a","scale":0.85},
 "k3":{"skin":"#e8b98f","shirt":"#f28c2a","hair":"long","hairColor":"#8a4a2a","scale":0.85},
}
H=[]
def h(id,x,side,color,**o): d={"id":id,"x":x,"side":side,"color":color}; d.update(o); H.append(d)
h("home",0,"n","#6fa8c8",doorColor="#c0392b",roof="#3d4a5a")
h("finn",9,"n","#b9a47e",doorColor="#2f5d8a",roof="#6d2f22"); h("n3",-9,"n","#c98b52"); h("n4",18,"n","#d9c27a"); h("sadk",-18,"n","#c46a4a",roof="#4a3b33")
h("bakery",-9,"s","#e8c9a0",sign="BAKERY",awning="#c0392b",counter=True)
h("lulu",0,"s","#b35a3c",roof="#5b3a28"); h("s3",9,"s","#a6784c"); h("s4",18,"s","#9c6b4e"); h("s5",-18,"s","#8f8f99")
world={"houses":H,"tower":[-40,0,90],"trees":[[-27,-9],[-27,9],[26,-10],[26,10]]}
S=[]
FINN={"finn":1.0}
def shot(at,**k):
    k["at"]=at
    if k.get("set") not in ("kitchen","bedroom"):
        sr=dict(FINN); sr.update(k.get("snowRoofs",{})); k["snowRoofs"]=sr
    S.append(k)
def P(t,x,y,z,**o): d={"type":t,"pos":[x,y,z]}; d.update(o); return d
def SN(x,z,sx=4.6,sz=4.0,top=10,n=600): return {"type":"snow","center":[x,z],"spread":[sx,sz],"top":top,"n":n}
FINNSNOW=SN(9,-9.5,4.8,4.2,11,700)
K=dict(set="kitchen"); BR=dict(set="bedroom")
NIGHT=dict(time="night",lanterns={"*":"on"})
BOWL={"type":"bowl","soup":"#e8a040","color":"#f4efe6"}

# 0 In this world, when someone is sad,
shot(0,actors=[{"id":"k1","pos":[-18.2,-4.4],"rot":0,"face":"worried","anim":"idle"}],cam={"on":"k1","shot":"close","angle":10,"push":1})
# 7 snow falls on their house.
shot(7,snowRoofs={"sadk":{"amt":0.0,"to":0.8,"start":0.2,"dur":2.4}},weather=[SN(-18,-9.5)],
     actors=[{"id":"k1","pos":[-18.2,-4.0],"rot":0,"face":"sad","anim":"idle"}],
     cam={"pos":[-18,3.0,5.4],"to":[-18,3.4,5.8],"look":[-18,3.8,-7],"fov":66})
# 12 Only their house,
shot(12,snowRoofs={"sadk":0.8},weather=[SN(-18,-9.5)],cam={"pos":[-13.5,6.5,5.2],"to":[-13.0,6.8,5.6],"look":[-13.5,3,-7],"fov":66})
# 15 and nobody else's.
shot(15,actors=[{"id":"k2","pos":[-9.2,-4.4],"rot":0,"face":"grin","anim":"wave"}],cam={"on":"k2","shot":"medium","angle":-15,"push":1})
# 18 When Baker Bram burned the birthday cake,
shot(18,actors=[{"id":"bram","pos":[-9.0,4.8],"rot":180,"face":"shocked","anim":"holdBoth","hold":{"type":"cake","candle":False},"steam":True}],
     cam={"pos":[-8.9,2.0,0.6],"to":[-8.9,2.0,1.0],"look":[-8.9,1.6,5.0],"fov":56})
# 25 a little snow fell on the bakery.
shot(25,snowRoofs={"bakery":{"amt":0,"to":0.4,"dur":2.0}},weather=[SN(-9,9.5,4.6,4.0,10,350)],
     actors=[{"id":"bram","pos":[-9.6,4.8],"rot":180,"face":"sad","anim":"idle"}],
     cam={"pos":[-9,3.2,-5.6],"to":[-9,3.6,-5.9],"look":[-9,3.6,7],"fov":62})
# 32 When Lulu lost her red ball,
shot(32,actors=[{"id":"lulu","pos":[0.3,4.6],"rot":180,"face":"worried","anim":"lookAround"}],
     cam={"pos":[0.2,1.5,1.2],"to":[0.2,1.5,1.6],"look":[0.2,1.1,4.8],"fov":55})
# 38 her roof turned white for a whole afternoon.
shot(38,snowRoofs={"lulu":{"amt":0,"to":0.9,"dur":2.6}},weather=[SN(0,9.5)],
     actors=[{"id":"lulu","pos":[0.3,4.6],"rot":180,"face":"sad","anim":"idle"}],
     cam={"pos":[0,3.4,-5.4],"to":[0,3.8,-5.8],"look":[0,3.8,7],"fov":62})
# 46 Even Rex the dog got snowed on
shot(46,weather=[SN(-9,-4.2,0.55,0.55,3.2,90)],actors=[{"id":"rex","pos":[-9,-4.2],"rot":0,"anim":"sit","headUp":20}],
     cam={"pos":[-9,1.6,3.2],"to":[-9,1.5,2.8],"look":[-9,0.8,-4.2],"fov":34})
# 53 when he wasn't allowed on the couch.
shot(53,**BR,props=[P("bed",-1.6,0,-2.8,interior=True,color="#7a3b8c")],weather=[SN(0.9,-0.6,0.5,0.5,2.8,50)],
     actors=[{"id":"mom","pos":[-1.4,-0.6],"rot":30,"face":"angry","anim":"point"},{"id":"rex","pos":[0.9,-0.6],"rot":-40,"anim":"sit","headUp":10}],
     cam={"pos":[0,2.0,4.6],"to":[0,2.0,4.2],"look":[-0.2,1.1,-0.8],"fov":56})
# 60 So everyone always knows who's having a bad day.
shot(60,snowRoofs={"sadk":0.8},weather=[SN(-18,-9.5)],
     actors=[{"id":"k1","pos":[-18.2,-4.2],"rot":0,"face":"sad","anim":"idle"},{"id":"k2","pos":[-14.6,-1.6],"rot":-110,"face":"worried","anim":"point"},
             {"id":"k3","pos":[-13.4,-0.4],"rot":-120,"face":"surprised","anim":"idle"}],
     cam={"pos":[-11,4.2,5.2],"to":[-11.5,4.2,5.6],"look":[-16,2.2,-4],"fov":60})
# 69 There's only one rule.
shot(69,actors=[{"id":"me","pos":[0.4,-4.6],"rot":0,"face":"neutral","anim":"pointUp","talk":True}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 73 If you see snow on a house,
shot(73,snowRoofs={"sadk":0.8},weather=[SN(-18,-9.5)],
     actors=[{"id":"k2","pos":[-12.5,0.5],"walkTo":[-16.4,-2.6],"rot":-130,"face":"happy","anim":"hold","hold":BOWL},
             {"id":"k3","pos":[-11.5,1.6],"walkTo":[-15.2,-1.6],"rot":-130,"face":"happy","anim":"hold","hold":"cloth"}],
     cam={"pos":[-10.5,3.4,6.5],"to":[-11.5,3.2,6.0],"look":[-15,1.8,-3],"fov":60})
# 80 you bring something warm.
shot(80,snowRoofs={"sadk":0.8},weather=[SN(-18,-9.5)],
     actors=[{"id":"k1","pos":[-18.6,-4.2],"rot":70,"faceAt":[[0,"sad"],[0.8,"happy"]],"anim":"idle"},{"id":"k2","pos":[-17.0,-4.0],"rot":-80,"face":"happy","anim":"offer","hold":BOWL}],
     cam={"pos":[-17.8,1.6,-0.4],"to":[-17.8,1.6,-0.8],"look":[-17.8,1.2,-4.1],"fov":55})
# 84 Soup, cocoa,
shot(84,actors=[{"id":"k3","pos":[0,-4.4],"rot":0,"face":"grin","anim":"offer","hold":{"type":"bowl","soup":"#6b3f1f","color":"#3b8be0"}}],cam={"on":"k3","shot":"close","angle":-10,"push":1})
# 86 a blanket, anything.
shot(86,actors=[{"id":"k2","pos":[-0.9,-4.2],"rot":15,"face":"happy","anim":"offer","hold":"cloth"},{"id":"bram","pos":[0.9,-4.4],"rot":-15,"face":"happy","anim":"offer","hold":{"type":"bread","n":2}}],
     cam={"pos":[0,1.8,0.6],"to":[0,1.8,0.2],"look":[0,1.3,-4.3],"fov":55})
# 89 Here's the weird part.
shot(89,actors=[{"id":"me","pos":[0.4,-4.6],"rot":0,"face":"suspicious","anim":"lean","talk":True}],cam={"on":"me","shot":"close","angle":20,"push":1})
# 93 Old Mister Finn's house has been covered in snow
shot(93,weather=[FINNSNOW],cam={"pos":[9,3.2,7.5],"to":[9,3.6,6.0],"look":[9,4.0,-7],"fov":62})
# 101 for forty years.
shot(101,weather=[FINNSNOW],cam={"pos":[4,6,5.4],"to":[3,8,5.6],"look":[7,3,-6],"fov":64})
# 105 But every time you see him, he's smiling.
shot(105,weather=[SN(8.4,-4.4,0.7,0.6,4.0,110),FINNSNOW],actors=[{"id":"finn","pos":[8.4,-4.4],"rot":0,"face":"grin","anim":"wave"}],
     cam={"on":"finn","shot":"close","angle":10,"push":1})
# 113 Me?
shot(113,actors=[{"id":"me","pos":[0.4,-4.6],"rot":0,"face":"happy","anim":"wave"}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 114 Last week, my dog Pepper ran away.
shot(114,actors=[{"id":"me","pos":[-0.8,-4.0],"rot":40,"face":"shocked","anim":"point"},{"id":"pepper","pos":[0.4,-3.0],"walkTo":[2.6,0.2],"rot":45}],
     cam={"pos":[-2.8,2.0,3.6],"to":[-2.4,2.0,3.8],"look":[0.4,1.0,-1.6],"fov":64})
# 121 I cried all night long.
shot(121,**BR,time="night",props=[P("bed",0,0,-2.8,interior=True,color="#2fb0a8")],
     actors=[{"id":"me","pos":[0,-1.5],"y":0.62,"rot":0,"face":"sad","anim":"lie"}],cam={"pos":[0,4.6,-1.2],"to":[0,4.3,-1.4],"look":[0,0.8,-3.6],"fov":55})
# 126 In the morning, I ran outside
shot(126,time="dawn",actors=[{"id":"me","pos":[-1.2,-5.2],"walkTo":[0,-1.2],"rot":10,"face":"worried","anim":"run"}],
     cam={"pos":[0.6,1.6,3.6],"to":[0.4,1.6,3.0],"look":[-0.4,1.0,-3],"fov":56})
# 133 to see the snow on our roof.
shot(133,time="dawn",actors=[{"id":"me","pos":[0.4,-1.0],"rot":200,"face":"worried","anim":"idle","headUp":-25}],
     cam={"pos":[1.6,1.6,2.6],"to":[1.6,1.8,2.9],"look":[0,4.6,-7],"fov":60})
# 139 There wasn't a single flake.
shot(139,time="dawn",cam={"pos":[0,4.6,1.5],"to":[0,4.8,1.0],"look":[0,6.0,-9],"fov":55})
# 144 Instead,
shot(144,time="dawn",actors=[{"id":"me","pos":[2.0,-1.4],"faceTo":[9,-7],"face":"shocked","anim":"scared"}],
     cam={"pos":[5.2,1.7,-4.0],"to":[5.0,1.6,-3.6],"look":[2.0,1.2,-1.4],"fov":55})
# 147 Mister Finn's house was buried up to the chimney.
shot(147,time="dawn",snowRoofs={"finn":{"amt":1.0,"to":1.6,"dur":2.2}},weather=[SN(9,-9.5,5,4.5,12,1000)],
     actors=[{"id":"me","pos":[4.6,0.6],"rot":220,"face":"shocked","anim":"idle"}],
     cam={"pos":[4.0,4.0,5.4],"to":[5.0,4.4,5.2],"look":[9,3.4,-7],"fov":62})
# 154 So I made a bowl of soup
shot(154,**K,actors=[{"id":"me","pos":[0,1.4],"rot":0,"face":"worried","anim":"hold","hold":BOWL}],
     cam={"pos":[0,2.0,5.0],"to":[0,1.9,4.4],"look":[0,1.3,1.0],"fov":52})
SNOWD={"finn":1.2}
# 162 and knocked on his door.
shot(162,snowRoofs=SNOWD,weather=[FINNSNOW],actors=[{"id":"me","pos":[7.8,-5.4],"rot":180,"face":"worried","anim":"point","hold":BOWL}],
     cam={"pos":[9.4,1.8,-2.0],"to":[9.3,1.8,-2.4],"look":[7.8,1.3,-6.2],"fov":55})
# 166 He opened it,
shot(166,snowRoofs=SNOWD,weather=[FINNSNOW],houseMoves={"finn":{"door":"opening","doorDur":0.8}},
     actors=[{"id":"finn","pos":[7.8,-6.6],"rot":0,"face":"neutral","anim":"idle"},{"id":"me","pos":[6.6,-4.6],"rot":140,"face":"worried","anim":"hold","hold":BOWL}],
     cam={"pos":[9.4,1.8,-1.6],"to":[9.2,1.8,-2.0],"look":[7.9,1.6,-6.2],"fov":55})
OPEN={"finn":{"door":"open"}}
# 169 looked at me, and smiled.
shot(169,snowRoofs=SNOWD,weather=[FINNSNOW],houseMoves=OPEN,actors=[{"id":"finn","pos":[7.8,-6.0],"rot":10,"faceAt":[[0,"neutral"],[0.8,"happy"]],"anim":"idle"}],
     cam={"on":"finn","shot":"close","angle":15,"push":1})
# 174 "So you're the one," he said.
shot(174,snowRoofs=SNOWD,weather=[FINNSNOW],houseMoves=OPEN,actors=[{"id":"finn","pos":[7.8,-6.0],"rot":10,"face":"smug","anim":"point","talk":True}],
     cam={"on":"finn","shot":"extreme","angle":5,"push":1})
# 180 He told me the snow doesn't always fall on the sad person.
shot(180,snowRoofs=SNOWD,weather=[FINNSNOW],houseMoves=OPEN,
     actors=[{"id":"finn","pos":[7.6,-5.8],"rot":60,"face":"happy","anim":"think","talk":True},{"id":"me","pos":[9.2,-5.0],"rot":-110,"face":"worried","anim":"hold","hold":BOWL}],
     cam={"pos":[8.6,1.7,-1.2],"to":[8.6,1.7,-1.6],"look":[8.4,1.4,-5.4],"fov":52})
# 192 Sometimes it falls on the one who carries it for them.
shot(192,snowRoofs=SNOWD,weather=[SN(7.8,-5.6,0.6,0.5,4.0,50)],houseMoves=OPEN,
     actors=[{"id":"finn","pos":[7.8,-5.6],"rot":10,"face":"happy","anim":"hold","hold":BOWL,"headUp":-15}],
     cam={"on":"finn","shot":"medium","angle":10,"push":1})
# 203 He's been carrying the whole town's sadness for forty years.
shot(203,snowRoofs=SNOWD,weather=[FINNSNOW],cam={"pos":[6,8.5,5.4],"to":[12,8.5,5.4],"look":[9,3,-7],"fov":64})
# 213 "I'm getting old, kid," he whispered.
shot(213,snowRoofs=SNOWD,weather=[FINNSNOW],houseMoves=OPEN,actors=[{"id":"finn","pos":[7.8,-5.8],"rot":10,"face":"sad","anim":"lean","talk":True}],
     cam={"on":"finn","shot":"close","angle":-10,"push":1})
# 219 "Someone has to take over."
shot(219,snowRoofs=SNOWD,weather=[FINNSNOW],actors=[{"id":"me","pos":[8.6,-4.4],"rot":-10,"face":"shocked","anim":"hold","hold":BOWL}],
     cam={"on":"me","shot":"close","angle":0,"push":1,"shake":0.3})
# 224 That night, I heard Pepper barking outside my window.
shot(224,**NIGHT,actors=[{"id":"pepper","pos":[0.4,-4.2],"rot":160,"anim":"sit","talk":True,"headUp":35}],
     cam={"pos":[1.8,1.1,-0.8],"to":[1.6,1.1,-1.1],"look":[0.2,1.4,-5.2],"fov":56})
# 229 barking outside my window.
shot(229,**BR,time="night",props=[P("bed",2.6,0,-2.8,interior=True,color="#2fb0a8")],actors=[{"id":"me","pos":[-2.2,-2.6],"rot":20,"face":"surprised","anim":"idle"}],
     cam={"pos":[-1.2,1.6,1.6],"to":[-1.3,1.6,1.2],"look":[-2.3,1.8,-3.4],"fov":55})
# 233 And the first snowflake
shot(233,**NIGHT,weather=[SN(0,-9.5,4.4,3.6,10,60)],actors=[{"id":"pepper","pos":[0.5,-2.6],"rot":180,"anim":"wag","headUp":40}],
     cam={"pos":[0,2.4,4.8],"to":[0,2.8,4.2],"look":[0,4.0,-7],"fov":60})
# 237 landed on my roof.
shot(237,**NIGHT,snowRoofs={"home":{"amt":0,"to":0.35,"start":0.4,"dur":2.4}},weather=[SN(0,-9.5,4.4,3.6,10,160)],
     cam={"pos":[0,5.6,3.6],"to":[0,5.8,3.0],"look":[0,6.0,-8],"fov":55})
story={"title":"Snow Falls on Sad Houses ❄️","time":"day","tail":1.8,"cast":cast,"world":world,"shots":S}
json.dump(story,open(sys.argv[1] if len(sys.argv)>1 else "story.json","w"),indent=1,ensure_ascii=False)
print(len(S),"shots")
