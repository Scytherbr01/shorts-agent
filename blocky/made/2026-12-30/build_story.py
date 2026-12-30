import json, sys
# Your Wish Hangs Over Your House: wishes float out of your head as glowing balls and hang over your roof until they come true.
# New renderer features: orb props take "bob" (float amplitude), "appearAt" (sec, grows in), "popAt" (sec, bursts) and a glow that scales with r ("glowSize").
cast={
 "me":{"shirt":"#2fb0a8","pants":"#2b3a55","hair":"short","hairColor":"#6b3f1f","freckles":True,"scale":0.85},
 "little":{"shirt":"#2fb0a8","pants":"#2b3a55","hair":"short","hairColor":"#6b3f1f","freckles":True,"scale":0.62},
 "theo":{"skin":"#a8693f","shirt":"#f28c2a","pants":"#3a2e46","hair":"curly","hairColor":"#1d1a1a","scale":0.85},
 "tdad":{"skin":"#a8693f","shirt":"#4a6fa5","pants":"#444","hair":"short","hairColor":"#1d1a1a","mustache":True},
 "tmom":{"skin":"#a8693f","shirt":"#e8c93b","pants":"#3a2e26","hair":"bun","hairColor":"#1d1a1a"},
 "pike":{"skin":"#e8b98f","shirt":"#5b8a4a","pants":"#444","hair":"short","hairColor":"#8a8a8a","mustache":True,"glasses":True},
 "nell":{"skin":"#f6d5b5","shirt":"#f4efe6","pants":"#3a2e26","hair":"bun","hairColor":"#c0703a","hat":"baker","apron":True},
 "tia":{"skin":"#f2c79b","shirt":"#f4a6c8","pants":"#7a4a8a","hair":"pigtails","hairColor":"#e0b050","scale":0.72},
 "k1":{"skin":"#f6d5b5","shirt":"#f2c037","hair":"curly","hairColor":"#c0703a","scale":0.85},
 "k2":{"skin":"#a8693f","shirt":"#4cbf4f","hair":"short","hairColor":"#1d1a1a","scale":0.85},
 "k3":{"skin":"#e8b98f","shirt":"#9b59b6","hair":"pigtails","hairColor":"#8a4a2a","scale":0.85},
}
H=[]
def h(id,x,side,color,**o): d={"id":id,"x":x,"side":side,"color":color}; d.update(o); H.append(d)
h("home",0,"n","#6fa8c8",doorColor="#c0392b",roof="#3d4a5a")
h("bell",-9,"n","#c98b52",doorColor="#6b3f8a"); h("pike",9,"n","#b9a47e",doorColor="#2f5d8a",roof="#6d2f22"); h("tia",18,"n","#d9c27a",doorColor="#c0397a"); h("n5",-18,"n","#c46a4a",roof="#4a3b33")
h("bakery",-9,"s","#e8c9a0",sign="BAKERY",awning="#c0392b",counter=True)
h("theo",0,"s","#b35a3c",roof="#5b3a28"); h("s3",9,"s","#a6784c"); h("s4",18,"s","#9c6b4e"); h("s5",-18,"s","#8f8f99")
world={"houses":H,"tower":[-40,0,90],"trees":[[-27,-9],[-27,9],[26,-10],[26,10]]}
S=[]
def P(t,x,y,z,**o): d={"type":t,"pos":[x,y,z]}; d.update(o); return d
GOLD="#ffd36b"
def orb(x,y,z,c,r,**o): return P("orb",x,y,z,color=c,r=r,bob=o.pop("bob",0.18),**o)
MINE=orb(0,9.4,-10,GOLD,0.9)
THEO=orb(0,9.4,10,GOLD,0.75)
PIKE=orb(9,9.2,-10,"#6fc3ff",0.55)
GREEN=orb(9,9.0,10,"#7dff9a",0.45)
TIA=[orb(18+dx,y,-10+dz,c,r) for dx,y,dz,c,r in [(-2.4,8.4,-1,"#ff9ad5",.32),(-1.2,9.6,0,"#ffd36b",.28),(0,8.6,-1.5,"#9ad7ff",.36),(1.3,9.9,-.5,"#c79aff",.3),(2.5,8.5,0,"#ff9ad5",.3),
     (-.6,10.6,1,"#9affc2",.26),(1.6,8.0,1,"#ffb36b",.28),(-2.0,10.2,1.2,"#ff7a7a",.25),(.6,11.2,-.8,"#ff9ad5",.24),(2.6,10.4,1.2,"#9ad7ff",.26),(-1.4,7.8,1.4,"#fff27a",.28)]]
def street(early=True, theo=False):
    o=[MINE,GREEN]+TIA
    if early: o.append(PIKE)
    if theo: o.append(THEO)
    return o
def shot(at,**k):
    k["at"]=at; k.setdefault("time","dusk")
    L={"*":"on"}
    if at<152: L["theo"]="off"
    L.update(k.pop("lanterns",{})); k["lanterns"]=L
    if "props" not in k and k.get("set") is None: k["props"]=street(at<43, at>=156)
    S.append(k)

# 0 In this world,
shot(0,cam={"pos":[-7,3.2,4.5],"to":[-4,3.4,4.5],"look":[6,6.0,-8],"fov":62})
# 3 when you make a wish,
shot(3,actors=[{"id":"k1","pos":[18.2,-4.6],"rot":0,"face":"sleepy","anim":"think"}],cam={"on":"k1","shot":"medium","angle":10,"push":1})
# 8 it floats out of your head as a glowing ball.
shot(8,props=street()[:-1]+[orb(18.2,2.4,-4.5,"#ff9ad5",0.3,bob=0,appearAt=0.2,to=[18.2,4.6,-4.9],moveStart=0.3,moveDur=2.6)],
     actors=[{"id":"k1","pos":[18.2,-4.6],"rot":0,"faceAt":[[0,"sleepy"],[0.6,"surprised"]],"anim":"idle"}],
     cam={"pos":[18.3,2.6,-0.4],"to":[18.3,2.8,-0.9],"look":[18.2,3.0,-4.6],"fov":58})
# 18 It hangs over your house
shot(18,props=street()[:-1]+[orb(18.2,4.6,-4.9,"#ff9ad5",0.3,bob=0,to=[18.6,8.9,-9],moveDur=2.4)],
     cam={"pos":[17.4,1.8,1.5],"to":[17.4,2.0,1.0],"look":[18,6.5,-8],"fov":62})
# 23 until it comes true.
shot(23,cam={"pos":[25,4.2,0],"to":[24,4.6,0],"look":[6,6.8,-1],"fov":60})
# 27 Mister Pike wished for a new bike.
shot(27,actors=[{"id":"pike","pos":[9.6,-4.6],"rot":0,"face":"happy","anim":"think"}],cam={"on":"pike","shot":"medium","angle":10,"push":1})
# 34 His wish glowed over his roof for a week,
shot(34,time="night",cam={"pos":[9,1.8,0.4],"to":[9,2.0,-0.2],"look":[9,7.4,-9],"fov":60})
# 43 then a bike showed up at his door.
shot(43,time="day",props=street(False)+[P("bike",7.6,0,-4.9,rot=90)],
     actors=[{"id":"pike","pos":[9.6,-4.4],"rot":-20,"faceAt":[[0,"surprised"],[0.6,"grin"]],"anim":"cheer"}],
     cam={"pos":[8.8,2.0,-0.4],"to":[8.8,2.0,-0.8],"look":[8.6,1.3,-5],"fov":56})
# 51 Baker Nell wished for rain,
shot(51,time="day",actors=[{"id":"nell","pos":[-9,4.8],"rot":180,"face":"worried","anim":"think","headUp":-15}],cam={"on":"nell","shot":"medium","angle":10,"push":1})
# 56 and her wish popped the second the first drop fell.
shot(56,time="day",weather="rain",props=street(False)+[orb(-9,9.2,10,"#9ad7ff",0.55,popAt=0.5)],
     cam={"pos":[-9,2.0,-2.4],"to":[-9,2.1,-2.0],"look":[-9,7.2,9],"fov":60})
# 66 Little Tia wishes for a puppy every single night.
shot(66,actors=[{"id":"tia","pos":[18.4,-4.6],"rot":0,"face":"happy","anim":"think"}],cam={"on":"tia","shot":"close","angle":-10,"push":1})
# 75 Her roof looks like a birthday party.
shot(75,time="night",cam={"pos":[18,1.6,1.0],"to":[18,1.9,0.2],"look":[18,8.0,-9],"fov":62})
# 82 There's only one rule.
shot(82,actors=[{"id":"me","pos":[0.4,-4.6],"rot":0,"face":"neutral","anim":"pointUp"}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 86 Never touch somebody else's wish.
shot(86,props=street()+[orb(0,2.3,-3.5,"#c79aff",0.22,bob=0.08)],
     actors=[{"id":"k2","pos":[-0.9,-3.6],"rot":80,"face":"grin","anim":"offer"},{"id":"k3","pos":[0.9,-3.6],"rot":-80,"face":"angry","anim":"shake"}],
     cam={"pos":[0,1.7,0.6],"to":[0,1.7,0.2],"look":[0,1.6,-3.6],"fov":55})
# 91 Here's the weird part.
shot(91,actors=[{"id":"me","pos":[0.4,-4.6],"rot":0,"face":"suspicious","anim":"lean"}],cam={"on":"me","shot":"close","angle":20,"push":1})
# 95 Grown-ups almost never make wishes anymore.
shot(95,time="day",crowd={"n":10,"center":[-6,-1],"spread":[5,2],"faces":["neutral","sleepy","neutral"],"anims":["cross","idle","hips"],"look":"cam"},
     cam={"pos":[-6,3.0,6.0],"to":[-6,2.8,5.0],"look":[-6,1.2,-1.5],"fov":60})
# 101 Their roofs stay dark.
shot(101,time="dusk",cam={"pos":[-13.5,2.0,2.2],"to":[-13.5,2.3,1.4],"look":[-13.5,7.0,-9],"fov":62})
# 105 Me?
shot(105,actors=[{"id":"me","pos":[0.4,-4.6],"rot":0,"face":"happy","anim":"wave"}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 106 I made one wish three years ago.
shot(106,time="night",props=[orb(0.4,1.75,-4.3,GOLD,0.26,bob=0,appearAt=0.4,to=[0.4,3.7,-4.8],moveStart=0.6,moveDur=2.6)],
     actors=[{"id":"little","pos":[0.4,-4.4],"rot":0,"faceAt":[[0,"sleepy"],[1.2,"happy"]],"anim":"idle"}],
     cam={"pos":[0.4,1.5,-0.6],"to":[0.4,1.6,-1.0],"look":[0.4,1.75,-4.6],"fov":62})
# 113 I wished for a best friend.
shot(113,time="day",props=street(False),actors=[{"id":"me","pos":[-0.6,-2.0],"rot":10,"face":"sad","anim":"hold","hold":"ball"},
     {"id":"k1","pos":[2.4,-4.4],"rot":70,"face":"grin","anim":"cheer"},{"id":"k2","pos":[3.6,-4.2],"rot":-70,"face":"grin","anim":"jump"}],
     cam={"pos":[-0.9,1.6,1.8],"to":[-0.8,1.6,1.4],"look":[0.4,1.2,-2.6],"fov":58})
# 119 It's still up there, the biggest wish on the street.
shot(119,cam={"pos":[0,1.4,2.0],"to":[0,1.8,0.8],"look":[0,8.2,-9],"fov":60})
# 129 Kids point at it on the way to school.
shot(129,time="day",actors=[{"id":"k1","pos":[-1.4,-2.0],"rot":90,"face":"surprised","anim":"pointUp"},{"id":"k2","pos":[0,-2.2],"rot":90,"face":"grin","anim":"pointUp"},{"id":"k3","pos":[1.4,-2.0],"rot":90,"face":"happy","anim":"pointUp"}],
     cam={"pos":[0,1.6,4.6],"to":[0,1.6,4.2],"look":[0,4.6,-6],"fov":62})
# 138 Then last week, a new family moved
shot(138,time="day",props=street(False)+[P("crate",-2.2,0,4.4),P("crate",-2.2,0.6,4.4),P("crate",2.8,0,3.6)],
     actors=[{"id":"tdad","pos":[3.6,2.2],"walkTo":[1.6,5.4],"rot":150,"face":"happy","anim":"holdBoth","hold":"crate"},{"id":"tmom","pos":[-1.2,3.6],"rot":200,"face":"happy","anim":"wave"}],
     cam={"pos":[0.6,2.2,-2.4],"to":[0.6,2.2,-2.0],"look":[0.6,1.5,5],"fov":58})
# 145 into the empty house across the road.
shot(145,time="day",props=street(False)+[P("crate",-2.2,0,4.4),P("crate",-2.2,0.6,4.4),P("crate",2.8,0,3.6)],
     cam={"pos":[0,2.6,-3.6],"to":[0,2.8,-4.4],"look":[0,3.4,8],"fov":60})
# 152 A boy named Theo.
shot(152,time="day",actors=[{"id":"theo","pos":[1.6,5.0],"rot":180,"face":"worried","anim":"nervous"}],cam={"on":"theo","shot":"close","angle":10,"push":1})
# 156 That night, a second wish floated up over his roof.
shot(156,time="night",props=street(False)+[orb(0,5.8,8.2,GOLD,0.75,bob=0,appearAt=0.6,to=[0,9.4,10],moveStart=0.8,moveDur=2.6)],
     cam={"pos":[0,1.8,-3.0],"to":[0,2.0,-3.6],"look":[0,7.4,9],"fov":60})
# 166 Same color as mine.
shot(166,time="night",cam={"pos":[0,38,1.6],"to":[0,35,1.4],"look":[0,0,0],"fov":58})
# 170 I knocked on his door to say hi.
shot(170,time="day",actors=[{"id":"me","pos":[1.0,5.2],"rot":10,"face":"happy","anim":"point"}],cam={"pos":[3.8,1.7,2.4],"to":[3.6,1.7,2.8],"look":[1.0,1.4,6.0],"fov":55})
# 178 He told me what he wished for.
shot(178,time="day",actors=[{"id":"theo","pos":[1.2,5.6],"rot":180,"face":"neutral","anim":"idle","talk":True},{"id":"me","pos":[-0.2,4.3],"rot":40,"face":"happy","anim":"idle"}],
     cam={"pos":[2.6,1.7,2.6],"to":[2.4,1.7,3.0],"look":[0.9,1.5,5.4],"fov":55})
# 185 To go back home.
shot(185,time="day",actors=[{"id":"theo","pos":[1.2,5.6],"rot":180,"face":"sad","anim":"idle","talk":True}],cam={"on":"theo","shot":"close","angle":0,"push":1})
# 189 If his wish comes true, he leaves.
shot(189,actors=[{"id":"theo","pos":[1.6,2.0],"walkTo":[-2.4,1.6],"rot":-90,"face":"sad","anim":"idle"}],
     cam={"pos":[-6.0,1.6,0.2],"to":[-5.8,1.6,0.4],"look":[-1,1.3,2.2],"fov":55})
# 196 If mine comes true, he stays.
shot(196,time="day",actors=[{"id":"me","pos":[-0.6,-1.0],"rot":10,"face":"grin","anim":"cheer"},{"id":"theo","pos":[0.6,-1.0],"rot":-10,"face":"grin","anim":"wave"}],
     cam={"pos":[0,1.5,2.8],"to":[0,1.5,2.4],"look":[0,1.2,-1],"fov":52})
# 202 Two wishes can't both come true.
shot(202,time="night",theo_=None,actors=[{"id":"me","pos":[0.4,-1.0],"rot":0,"face":"worried","anim":"nervous"}],cam={"on":"me","shot":"close","angle":-15,"push":1})
# 208 And tonight,
shot(208,time="night",actors=[{"id":"me","pos":[0.2,-1.0],"rot":0,"face":"shocked","anim":"idle","headUp":-25}],cam={"pos":[0.2,0.9,1.8],"to":[0.2,0.9,1.5],"look":[0.2,2.6,-2],"fov":58})
# 210 they started floating toward each other.
fin=[MINE|{"to":[0,9.4,-1.8],"moveStart":0.2,"moveDur":3.2,"bob":0},THEO|{"to":[0,9.4,1.8],"moveStart":0.2,"moveDur":3.2,"bob":0},GREEN]+TIA
shot(210,time="night",props=fin,cam={"pos":[0,38,1.6],"to":[0,28,1.2],"look":[0,0,0],"fov":58})
for s in S: s.pop("theo_",None)
story={"title":"Your Wish Hangs Over Your House 🌟","time":"dusk","tail":1.8,"cast":cast,"world":world,"shots":S}
json.dump(story,open(sys.argv[1] if len(sys.argv)>1 else "story.json","w"),indent=1,ensure_ascii=False)
print(len(S),"shots")
