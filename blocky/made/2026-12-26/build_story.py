import json, sys
# Lies Make You Taller: every lie adds an inch. Heights are cast/shot "scale"; growth is "scaleTo".
cast={
 "me":{"shirt":"#2fb0a8","pants":"#2b3a55","hair":"short","hairColor":"#6b3f1f","freckles":True,"scale":0.68},
 "bram":{"skin":"#f2c79b","shirt":"#f4efe6","pants":"#3a2e26","hair":"short","hairColor":"#3a2a1a","hat":"baker","apron":True,"mustache":True,"scale":1.5},
 "lulu":{"skin":"#8d5a3a","shirt":"#e05a9a","pants":"#2b3a55","hair":"pigtails","hairColor":"#1d1a1a","scale":1.3},
 "ike":{"skin":"#f6d5b5","shirt":"#5b8a4a","pants":"#444","hair":"short","hairColor":"#d6d6d6","glasses":True,"mustache":True,"vest":True,"hat":"top","scale":0.7},
 "pal":{"skin":"#e8b98f","shirt":"#f2c037","pants":"#2b3a55","hair":"curly","hairColor":"#c0703a","scale":0.85},
 "teach":{"skin":"#c68c5a","shirt":"#7b4fc9","pants":"#333","hair":"bun","hairColor":"#2a1a12","glasses":True,"scale":1.0},
 "mom":{"skin":"#f2c79b","shirt":"#e8413b","pants":"#2b3a55","hair":"long","hairColor":"#6b3f1f","apron":True,"scale":1.0},
 "k1":{"skin":"#f6d5b5","shirt":"#3b8be0","hair":"spiky","hairColor":"#e0b040","scale":0.85},
 "k2":{"skin":"#a8693f","shirt":"#4cbf4f","hair":"curly","hairColor":"#1d1a1a","scale":0.85},
 "k3":{"skin":"#e8b98f","shirt":"#f28c2a","hair":"long","hairColor":"#8a4a2a","scale":0.85},
 "rex":{"kind":"dog","scale":1.0},
}
H=[]
def h(id,x,side,color,**o): d={"id":id,"x":x,"side":side,"color":color}; d.update(o); H.append(d)
h("home",0,"n","#6fa8c8",doorColor="#c0392b",roof="#3d4a5a")
h("n2",9,"n","#b9a47e"); h("n3",-9,"n","#c98b52"); h("school",18,"n","#d9c27a",sign="SCHOOL"); h("n5",-18,"n","#c46a4a")
h("bakery",-9,"s","#e8c9a0",sign="BAKERY",awning="#c0392b",counter=True)
h("s2",0,"s","#b35a3c"); h("s3",9,"s","#a6784c"); h("s4",18,"s","#9c6b4e"); h("s5",-18,"s","#8f8f99")
TX=-32
world={"houses":H,"tower":[TX,0,90],"trees":[[-27,-9],[-27,9],[26,-10],[26,10]]}
S=[]
def shot(at,**k): k["at"]=at; S.append(k)
def P(t,x,y,z,**o): d={"type":t,"pos":[x,y,z]}; d.update(o); return d
DX=TX+2.08  # tower's street-facing wall
TINY=lambda **o: P("door",DX,0,0,rot=90,scale=0.36,closed=True,glow=True,**o)
NIGHT=dict(time="night",lanterns={"*":"on"})

# 0 In this world, every time you tell a lie,
shot(0,actors=[{"id":"bram","pos":[-1.9,0],"rot":15,"face":"smug","anim":"hips"},{"id":"ike","pos":[-0.85,0.4],"rot":5,"face":"happy","anim":"wave"},
               {"id":"lulu","pos":[0.05,0],"rot":0,"face":"grin","anim":"idle"},{"id":"me","pos":[0.95,0.4],"rot":-5,"face":"neutral","anim":"idle"},
               {"id":"pal","pos":[1.85,0],"rot":-15,"face":"happy","anim":"wave"}],
     cam={"pos":[0,2.8,6.3],"to":[0,2.7,5.8],"look":[0,1.9,0],"fov":66})
# 9 you grow a little taller.
shot(9,actors=[{"id":"pal","pos":[0,1],"rot":0,"faceAt":[[0,"smug"],[0.5,"surprised"]],"anim":"idle","scale":0.85,"scaleTo":1.05,"scaleStart":0.2,"scaleDur":0.8}],
     cam={"pos":[0,1.9,6.2],"to":[0,1.9,5.8],"look":[0,1.5,1],"fov":55})
# 14 One lie, one inch, every single time.
shot(14,actors=[{"id":"pal","pos":[0,1],"rot":0,"faceAt":[[0,"grin"],[1.0,"shocked"]],"anim":"pointUp","talk":True,"scale":1.05,"scaleTo":1.3,"scaleStart":0.5,"scaleDur":1.0}],
     cam={"pos":[2,1.6,5.8],"to":[1.6,1.6,5.4],"look":[0,2.2,1],"fov":58})
# 21 Baker Bram swears his bread is fresh every morning.
shot(21,actors=[{"id":"bram","pos":[-9,4.6],"rot":180,"face":"smug","anim":"offer","hold":{"type":"bread","n":2},"talk":True}],
     cam={"pos":[-9.5,3.4,-1.6],"to":[-9.4,3.3,-1.0],"look":[-9,3.0,4.6],"fov":55})
# 30 He has to duck to get through his own door.
shot(30,actors=[{"id":"bram","pos":[-7.8,6.1],"rot":180,"face":"worried","anim":"lean"}],
     cam={"pos":[-4.2,2.6,0.2],"to":[-4.6,2.6,0.6],"look":[-7.8,2.6,6.4],"fov":58})
# 40 Lulu told her teacher the dog ate her homework.
shot(40,actors=[{"id":"lulu","pos":[17.2,-3.4],"rot":60,"face":"worried","anim":"hold","hold":"note","talk":True,"scale":0.8,"scaleTo":0.95,"scaleStart":1.3,"scaleDur":0.6},
                {"id":"teach","pos":[19,-3.8],"rot":-70,"face":"suspicious","anim":"cross"}],
     cam={"pos":[18.3,1.9,2.2],"to":[18.2,1.9,1.8],"look":[18.1,1.4,-3.6],"fov":55})
# 49 Now she's the tallest kid in class.
shot(49,actors=[{"id":"k1","pos":[16.4,-3.4],"rot":20,"face":"surprised","anim":"idle","headTo":[18,-3.6]},{"id":"lulu","pos":[18,-3.6],"rot":0,"face":"sad","anim":"idle"},
                {"id":"k2","pos":[19.5,-3.3],"rot":-20,"face":"shocked","anim":"idle","headTo":[18,-3.6]},{"id":"k3","pos":[17.3,-2.4],"rot":10,"face":"surprised","anim":"point"}],
     cam={"pos":[18,2.4,4.2],"to":[18,2.3,3.6],"look":[18,1.8,-3.4],"fov":55})
# 56 Even Rex the dog grew,
shot(56,actors=[{"id":"rex","pos":[0,1],"rot":0,"anim":"tilt","scale":1.0,"scaleTo":1.8,"scaleStart":0.3,"scaleDur":1.0}],
     cam={"pos":[0,1.6,5.2],"to":[0,1.6,4.8],"look":[0,1.1,1],"fov":55})
# 61 after pretending he never touched the cookies.
shot(61,set="kitchen",props=[P("plate",0,1.0,0),P("crumbs",0.3,1.02,0.2),P("crumbs",0.6,0.02,1.4),P("cookie",0.9,0.03,1.6)],
     actors=[{"id":"rex","pos":[0.6,1.6],"rot":10,"anim":"wag","scale":1.8,"crumbs":True}],
     cam={"pos":[0.6,2.0,5.4],"to":[0.6,1.9,5.0],"look":[0.4,1.0,1.0],"fov":55})
# 68 There's only one rule.
shot(68,actors=[{"id":"me","pos":[-1.2,-4.6],"rot":0,"face":"neutral","anim":"pointUp","talk":True}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 72 You can never shrink back down.
shot(72,actors=[{"id":"bram","pos":[-9,4.6],"rot":180,"face":"sad","anim":"facepalm"}],
     cam={"pos":[-9,1.2,0.4],"to":[-9,1.2,0.8],"look":[-9,3.6,4.6],"fov":58})
# 78 Not even if you say sorry.
shot(78,actors=[{"id":"lulu","pos":[17.4,-3.4],"rot":55,"face":"sad","anim":"offer","talk":True},
                {"id":"teach","pos":[19,-3.8],"rot":-70,"face":"neutral","anim":"shake"}],
     cam={"pos":[18.2,2.6,2.4],"to":[18.2,2.5,2.0],"look":[18.2,1.9,-3.6],"fov":55})
# 84 Here's the weird part.
shot(84,actors=[{"id":"me","pos":[-1.2,-4.6],"rot":0,"face":"smug","anim":"lean","talk":True}],cam={"on":"me","shot":"close","angle":20,"push":1})
# 88 Grandpa Ike is the shortest man on our street.
shot(88,actors=[{"id":"bram","pos":[-1.6,1],"rot":15,"face":"neutral","anim":"cross"},{"id":"ike","pos":[0,1.4],"rot":0,"face":"happy","anim":"wave"},
                {"id":"teach","pos":[1.4,1],"rot":-15,"face":"happy","anim":"idle","scale":1.25}],
     cam={"pos":[0,2.4,6.3],"to":[0,2.3,5.9],"look":[0,1.8,1],"fov":64})
# 97 He's ninety years old, and everyone says he's never told a single lie.
shot(97,actors=[{"id":"ike","pos":[0,1.4],"rot":0,"face":"happy","anim":"nod"}],
     crowd={"n":8,"center":[0,-2.2],"spread":[3.4,0.8],"faces":["happy","grin"],"anims":["cheer","idle","wave"],"look":[0,1.4],"seed":3},
     cam={"pos":[0,1.6,5.0],"to":[0,1.6,4.6],"look":[0,1.3,0.6],"fov":58})
# 110 Me?
shot(110,actors=[{"id":"me","pos":[1.4,-4.6],"rot":0,"face":"happy","anim":"wave"}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 111 I'm the shortest kid in town.
shot(111,actors=[{"id":"k1","pos":[16.6,-3.6],"rot":10,"face":"neutral","anim":"idle"},{"id":"me","pos":[17.6,-3.4],"rot":0,"face":"sad","anim":"shrug"},
                 {"id":"k2","pos":[18.6,-3.6],"rot":-10,"face":"neutral","anim":"idle"},{"id":"lulu","pos":[19.8,-3.8],"rot":-15,"face":"neutral","anim":"idle"}],
     cam={"pos":[18.2,2.2,4.4],"to":[18.2,2.1,3.8],"look":[18.2,1.6,-3.6],"fov":55})
# 117 At school, they call me Tiny.
shot(117,actors=[{"id":"me","pos":[18.3,-0.6],"rot":200,"face":"sad","anim":"idle"},
                 {"id":"k1","pos":[17.0,-3.4],"face":"grin","anim":"point","faceTo":[18.3,-0.6]},{"id":"k2","pos":[19.4,-3.5],"face":"grin","anim":"point","faceTo":[18.3,-0.6]},
                 {"id":"k3","pos":[18.2,-4.2],"face":"happy","anim":"jump","faceTo":[18.3,-0.6]}],
     cam={"pos":[17.2,1.6,3.6],"to":[17.3,1.6,3.2],"look":[18.3,1.1,-3.4],"fov":58})
# 123 So yesterday, I tried it.
shot(123,actors=[{"id":"me","pos":[1.2,-4.6],"rot":0,"face":"smug","anim":"hips"}],cam={"on":"me","shot":"close","angle":-15,"push":1})
# 128 I told my mom I already brushed my teeth.
shot(128,set="kitchen",actors=[{"id":"me","pos":[-0.6,2.1],"rot":40,"face":"grin","anim":"idle","talk":True},{"id":"mom","pos":[0.6,2.0],"rot":-40,"face":"suspicious","anim":"hips"}],
     cam={"pos":[0,2.0,7.0],"to":[0,1.9,6.5],"look":[0,1.4,2.0],"fov":52})
# 137 Nothing happened.
shot(137,set="kitchen",actors=[{"id":"me","pos":[-0.9,2.1],"rot":20,"faceAt":[[0,"surprised"],[0.6,"sad"]],"anim":"lookAround"}],cam={"on":"me","shot":"close","angle":0})
# 139 I told my friend Pal I could fly.
shot(139,actors=[{"id":"me","pos":[-0.7,1],"rot":50,"face":"grin","anim":"armsUp","talk":True},{"id":"pal","pos":[0.8,1],"rot":-50,"face":"suspicious","anim":"cross","scale":0.85}],
     cam={"pos":[0,1.8,5.6],"to":[0,1.8,5.2],"look":[0,1.2,1],"fov":55})
# 147 Still nothing.
shot(147,actors=[{"id":"me","pos":[-0.7,1],"rot":20,"face":"sad","anim":"shrug"}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 149 I said the sky was green, the sun was cold, and I was a famous singer.
shot(149,actors=[{"id":"me","pos":[0,1],"rot":0,"face":"grin","anim":"flail","talk":True}],
     cam={"pos":[0,0.6,4.4],"to":[0,0.6,4.0],"look":[0,2.4,0],"fov":66})
# 155 the sun was cold, and I was a famous singer.
shot(155,actors=[{"id":"me","pos":[0,1],"rot":15,"face":"happy","anim":"dance","talk":True},{"id":"pal","pos":[1.3,1.4],"rot":-40,"face":"suspicious","anim":"cross","scale":0.85}],
     cam={"pos":[0.6,1.5,5.6],"to":[0.6,1.5,5.2],"look":[0.6,1.1,1.2],"fov":55})
# 165 Not one inch.
shot(165,actors=[{"id":"me","pos":[0,1],"rot":0,"face":"sad","anim":"idle","headUp":-15}],cam={"on":"me","shot":"close","angle":10,"push":1})
# 168 That night, Grandpa Ike knocked on my window.
shot(168,**NIGHT,actors=[{"id":"ike","pos":[1.4,-4.6],"rot":130,"face":"neutral","anim":"point"}],
     cam={"pos":[4.6,1.6,-3.6],"to":[4.3,1.6,-3.8],"look":[1.2,1.2,-5.2],"fov":55})
# 176 He whispered that he can't grow either.
shot(176,**NIGHT,actors=[{"id":"ike","pos":[0.5,-4.2],"rot":-60,"face":"worried","anim":"lean","talk":True},{"id":"me","pos":[-0.5,-4.2],"rot":60,"face":"surprised","anim":"idle"}],
     cam={"pos":[0,1.5,-0.4],"to":[0,1.5,-0.8],"look":[0,1.0,-4.2],"fov":48})
# 183 He's been lying every day for ninety years.
shot(183,**NIGHT,actors=[{"id":"ike","pos":[0.5,-4.2],"rot":-20,"face":"smug","anim":"shrug","talk":True}],cam={"on":"ike","shot":"close","angle":0,"push":1})
# 191 "Kid," he said, "people like us aren't from here."
shot(191,**NIGHT,actors=[{"id":"ike","pos":[0.5,-4.2],"rot":-10,"face":"neutral","anim":"pointUp","talk":True}],cam={"on":"ike","shot":"extreme","angle":0,"push":1})
# 194 "people like us aren't from here."
shot(194,**NIGHT,actors=[{"id":"me","pos":[-0.5,-4.2],"rot":10,"face":"shocked","anim":"idle"}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 200 Then he showed me a tiny door at the bottom of the clock tower.
shot(200,**NIGHT,props=[TINY()],actors=[{"id":"ike","pos":[DX+1.4,-0.9],"rot":-20,"face":"neutral","anim":"point"},{"id":"me","pos":[DX+2.5,-0.3],"rot":15,"face":"surprised","anim":"idle"}],
     cam={"pos":[DX+4.0,1.7,5.2],"to":[DX+3.7,1.7,4.8],"look":[DX+1.3,0.9,-0.3],"lookTo":[DX+1.0,1.3,-0.3],"fov":56})
# 205 tiny door at the bottom of the clock tower.
shot(205,**NIGHT,props=[TINY()],cam={"pos":[DX+2.6,0.7,0.6],"to":[DX+2.2,0.65,0.45],"look":[DX,0.5,0],"fov":50})
# 214 And something on the other side was knocking back.
shot(214,**NIGHT,props=[TINY(knock=2.6)],actors=[{"id":"ike","pos":[DX+1.8,-0.6],"rot":95,"face":"scared","anim":"scared","headTo":"cam"},{"id":"me","pos":[DX+1.8,0.6],"rot":85,"face":"scared","anim":"scared","headTo":"cam"}],
     cam={"pos":[DX+6.2,1.3,0],"to":[DX+5.8,1.3,0],"look":[DX+1.6,0.9,0],"fov":52})
# 220 was knocking back.
shot(220,**NIGHT,props=[TINY(knock=2.6)],cam={"pos":[DX+1.9,0.5,0.0],"to":[DX+1.4,0.5,0.0],"look":[DX,0.45,0],"fov":52,"shake":1})
story={"title":"Lies Make You Taller 📏","time":"day","tail":1.6,"cast":cast,"world":world,"shots":S}
json.dump(story,open(sys.argv[1] if len(sys.argv)>1 else "story.json","w"),indent=1,ensure_ascii=False)
print(len(S),"shots")
