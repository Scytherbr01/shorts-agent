import json, sys
cast={
 "me":{"shirt":"#2fb0a8","pants":"#2b3a55","hair":"short","hairColor":"#6b3f1f","freckles":True,"scale":0.85},
 "bram":{"skin":"#f2c79b","shirt":"#f4efe6","pants":"#3a2e26","hair":"short","hairColor":"#3a2a1a","hat":"baker","apron":True,"mustache":True,"scale":1.0},
 "lulu":{"skin":"#8d5a3a","shirt":"#e05a9a","pants":"#2b3a55","hair":"pigtails","hairColor":"#1d1a1a","scale":0.8},
 "ike":{"skin":"#f6d5b5","shirt":"#5b8a4a","pants":"#444","hair":"short","hairColor":"#d6d6d6","glasses":True,"mustache":True,"vest":True,"scale":0.95},
 "pal":{"skin":"#e8b98f","shirt":"#f2c037","pants":"#2b3a55","hair":"curly","hairColor":"#c0703a","scale":1.0},
 "rex":{"kind":"dog"},
 "dog":{"kind":"dog","fur":"#f2f2f2","spot":"#333"},
}
H=[]
def h(id,x,side,color,**o): d={"id":id,"x":x,"side":side,"color":color}; d.update(o); H.append(d)
h("home",0,"n","#6fa8c8",doorColor="#c0392b",roof="#3d4a5a")
h("n2",9,"n","#b9a47e"); h("n3",-9,"n","#c98b52"); h("school",18,"n","#d9c27a",sign="SCHOOL"); h("n5",-18,"n","#c46a4a")
h("bakery",-9,"s","#e8c9a0",sign="BAKERY",awning="#c0392b",counter=True)
h("s2",0,"s","#b35a3c"); h("s3",9,"s","#a6784c"); h("s4",18,"s","#9c6b4e"); h("s5",-18,"s","#8f8f99")
world={"houses":H,"trees":[[-27,-9],[-27,9],[26,-10],[26,10],[-21,3.5]],
       "lines":[{"id":"crack","points":[[11.2,-1.6],[11.6,-1.9],[11.9,-1.5],[12.3,-1.9],[12.6,-1.6]],"color":"#2a2a2a","width":0.09,"hidden":True}]}
S=[]
def shot(at,**k): k["at"]=at; S.append(k)
def P(t,x,y,z,**o): d={"type":t,"pos":[x,y,z]}; d.update(o); return d
BC=True
STORM={"storm":True,"color":"#3c3f46"}
ATTIC=dict(set="bedroom",window="#7d8794")
ATTICDARK=dict(set="bedroom",window="#2a2f3a",time="night")

# 0 In this world, bad luck is real.
shot(0,crowd={"n":16,"center":[0,0],"spread":[8,2.4],"faces":["sad","worried","neutral","happy"],"anims":["idle","lookAround","nervous","idle"],"look":"cam","badCloud":0.55},
     cam={"pos":[13,6,3.8],"to":[12,6,3.6],"look":[-2,1,0],"fov":58})
# 7 You can actually see it.
shot(7,actors=[{"id":"ike","pos":[-2,-4.6],"rot":0,"face":"worried","anim":"idle","headUp":25,"badCloud":BC}],
     cam={"pos":[-2,2.9,1.2],"to":[-2,2.8,0.6],"look":[-2,2.6,-4.6],"fov":55})
# 12 It's a little gray cloud that floats over your head
shot(12,actors=[{"id":"pal","pos":[-6,1],"walkTo":[-1,1],"face":"sad","anim":"idle","badCloud":BC}],
     cam={"pos":[2.5,2.4,5.5],"to":[1.5,2.4,5.0],"look":[-3,1.8,1],"fov":55})
# 22 and rains only on you.
shot(22,actors=[{"id":"pal","pos":[-0.9,1],"rot":15,"face":"sad","anim":"idle","badCloud":BC},
                {"id":"ike","pos":[0.9,1],"rot":-15,"face":"grin","anim":"wave"}],
     cam={"pos":[0,2.4,6.2],"to":[0,2.3,5.6],"look":[0,2.3,1],"fov":55})
# 27 Baker Bram spilled the salt,
shot(27,props=[P("bowl",-8.6,0,4.1,soup="#ffffff",color="#ffffff"),P("crumbs",-8.4,0.03,3.7)],
     actors=[{"id":"bram","pos":[-9,4.9],"rot":180,"face":"shocked","anim":"scared"}],
     cam={"on":"bram","shot":"medium","angle":0,"push":1})
# 33 and his cloud rained on his bread all week.
shot(33,actors=[{"id":"bram","pos":[-9,4.9],"rot":180,"face":"sad","anim":"hold","hold":{"type":"bread","n":2},"badCloud":BC}],
     cam={"pos":[-9,2.6,0.6],"to":[-9,2.6,1.2],"look":[-9,2.3,4.9],"fov":55})
# 41 Lulu stepped on a crack,
shot(41,lines={"crack":"on"},actors=[{"id":"lulu","pos":[10.6,-1.75],"walkTo":[11.9,-1.75],"walkDur":0.7,"endRot":20,"faceAt":[[0,"happy"],[0.7,"shocked"]],"anim":"idle"}],
     cam={"pos":[13.6,1.7,1.6],"to":[13.3,1.6,1.3],"look":[11.6,0.6,-1.7],"fov":55})
# 47 and hers followed her all the way to school.
shot(47,actors=[{"id":"lulu","pos":[11,-2.2],"walkTo":[15.5,-2.6],"face":"sad","anim":"idle","badCloud":BC}],
     cam={"pos":[18.4,2.2,1.4],"to":[18,2.1,1.0],"look":[14,1.5,-2.8],"fov":58})
# 55 Even Rex the dog got one,
shot(55,actors=[{"id":"rex","pos":[0,1],"rot":0,"anim":"tilt","badCloud":{"size":0.7}}],
     cam={"pos":[0,1.4,4.4],"to":[0,1.3,3.9],"look":[0,1.0,1],"fov":55})
# 61 for digging up the garden.
shot(61,props=[P("cloth",-20.5,0.02,2.3,color="#5a3d22"),P("cloth",-21.2,0.03,2.8,color="#4a3019"),P("crumbs",-20.4,0.05,2.6),P("ball",-19.8,0,3.0,color="#3b8be0")],
     actors=[{"id":"rex","pos":[-20.8,2.0],"rot":20,"anim":"sniff","badCloud":{"size":0.7}}],
     cam={"pos":[-19.4,1.7,5.4],"to":[-20.3,1.6,5.0],"look":[-20.7,0.7,2.2],"fov":55})
# 66 There's only one rule.
shot(66,actors=[{"id":"me","pos":[-1.2,-4.6],"rot":0,"face":"neutral","anim":"pointUp","talk":True}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 70 Never, ever break a mirror.
shot(70,props=[P("mirror",0.3,0,-4.4,stand=True,w=0.9,h=1.3,rot=-20)],actors=[{"id":"me","pos":[-0.8,-4.2],"rot":15,"face":"suspicious","anim":"shake","talk":True}],
     cam={"pos":[-0.3,1.8,-0.4],"to":[-0.3,1.7,-0.9],"look":[-0.3,1.4,-4.3],"fov":55})
# 75 One broken mirror doesn't give you one cloud.
shot(75,time="dusk",props=[P("mirror",0,1.5,-4.4,w=1.0,h=1.4,broken=True)],cam={"pos":[0,1.6,-1.6],"to":[0,1.55,-2.2],"look":[0,1.5,-4.4],"fov":50})
# 83 It gives the whole street seven years of storms.
shot(83,weather="storm",crowd={"n":16,"center":[0,0],"spread":[8,2.4],"faces":["scared","worried","sad"],"anims":["scared","nervous","idle"],"look":"cam","badCloud":1,"badCloudSpec":STORM},
     cam={"pos":[12,5.5,3.8],"to":[11,5.2,3.6],"look":[-2,1.5,0],"fov":58})
# 92 Here's the weird part.
shot(92,actors=[{"id":"me","pos":[-1.2,-4.6],"rot":0,"face":"smug","anim":"lean","talk":True}],cam={"on":"me","shot":"close","angle":20,"push":1})
# 96 Nobody on our street owns a mirror anymore.
shot(96,crowd={"n":9,"center":[0,0],"spread":[2.6,1.4],"faces":["neutral","worried","suspicious"],"anims":["shake","shrug","cross"],"look":"cam","seed":4},
     cam={"pos":[0,2.6,5.6],"to":[0,2.5,5.0],"look":[0,1.3,0],"fov":58})
# 104 Grandpa Ike combs his hair by looking into the pond.
shot(104,props=[P("pond",-24,0,-0.5,r=2.2)],actors=[{"id":"ike","pos":[-24,2.1],"rot":180,"face":"happy","anim":"think","headUp":-25}],
     cam={"pos":[-24,2.0,-2.6],"to":[-24,2.0,-2.1],"look":[-24,1.3,2.1],"fov":55})
# 114 Me?
shot(114,actors=[{"id":"me","pos":[1.4,-4.6],"rot":0,"face":"happy","anim":"wave"}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 115 I found one.
shot(115,**ATTIC,props=[P("crate",0,0,-2.2,interior=True),P("cloth",0.1,0.93,-2.0,interior=True,color="#7a3b8c"),P("mirror",-0.1,1.3,-2.25,interior=True,w=0.45,h=0.6,handle=True)],
     actors=[{"id":"me","pos":[0.3,-0.6],"rot":180,"face":"surprised","anim":"point","headTo":[0,-2.2]}],
     cam={"pos":[-1.6,1.9,-3.9],"to":[-1.4,1.8,-3.6],"look":[0.1,1.3,-1.2],"fov":55})
# 118 A tiny mirror, hidden in the attic, wrapped in an old cloth.
shot(118,**ATTIC,props=[P("crate",0,0,-2.2,interior=True),P("cloth",0.1,0.93,-2.0,interior=True,color="#7a3b8c"),P("mirror",-0.1,1.3,-2.25,interior=True,w=0.45,h=0.6,handle=True)],
     cam={"pos":[0.4,1.6,-0.2],"to":[0.2,1.45,-0.7],"look":[0,1.2,-2.2],"fov":50})
# 130 I just wanted one look.
shot(130,**ATTIC,actors=[{"id":"me","pos":[0,-1.0],"rot":0,"face":"happy","anim":"hold","hold":{"type":"mirror","w":0.4,"h":0.55,"handle":True}}],cam={"on":"me","shot":"medium","angle":-20,"push":1})
# 135 But my dog bumped my elbow.
shot(135,**ATTIC,actors=[{"id":"me","pos":[0,-1.0],"rot":0,"faceAt":[[0,"happy"],[0.8,"shocked"]],"anim":"hold","hold":{"type":"mirror","w":0.4,"h":0.55,"handle":True}},
                         {"id":"dog","pos":[2.6,-0.2],"walkTo":[0.7,-0.8],"walkDur":0.8,"anim":"wag"}],
     cam={"pos":[0.6,2.0,3.4],"to":[0.6,1.9,3.0],"look":[0.6,1.2,-0.8],"fov":55})
# 141 Crash.
shot(141,**ATTIC,props=[P("shards",0.3,0,0.2,interior=True,r=1.0)],actors=[{"id":"me","pos":[0,-1.0],"rot":0,"face":"shocked","anim":"scared"}],
     cam={"on":"me","shot":"medium","angle":0,"push":-1,"shake":3})
# 142 The mirror broke into a hundred pieces.
shot(142,**ATTIC,props=[P("shards",0,0,0,interior=True,r=1.2,n=40)],cam={"pos":[0,3.2,1.6],"to":[0,2.6,1.2],"look":[0,0,0],"fov":55})
# 149 Outside, the sky went dark.
shot(149,time="dusk",sky="storm",flash=[1.0],cam={"pos":[8,5,10],"to":[7,5.5,9],"look":[0,3,-6],"fov":55})
# 154 Every cloud on the street started drifting toward our house.
shot(154,time="dusk",sky="storm",props=[P("cloud",-4.5,10.5,-1,color="#7a7f8a",to=[-1.6,8.2,-5],seed=2),P("cloud",4.5,11.5,0,color="#858a94",to=[1.6,9,-6],seed=4),
                               P("cloud",-2,13,1,color="#6e737d",to=[0,10,-6.5],seed=6),P("cloud",3,9,-1,color="#7a7f8a",to=[0.8,7.6,-4],seed=8)],
     cam={"pos":[0,2,5.2],"to":[0,2.1,4.8],"look":[0,6.2,-6],"fov":66})
# 164 The neighbours came out, one by one, and stared at my window.
shot(164,time="dusk",sky="storm",crowd={"n":12,"center":[0,1.5],"spread":[4,2],"faces":["suspicious","neutral","worried"],"anims":["idle"],"look":[0,-7],"seed":7},
     cam={"pos":[0,3.6,-5.6],"to":[0,3.5,-5.2],"look":[0,1.6,2],"fov":58})
# 176 I hid the pieces under my bed.
shot(176,**ATTICDARK,props=[P("bed",1.8,0,-2.6,interior=True,color="#3b8be0"),P("shards",0.6,0,-1.4,interior=True,r=0.5,n=14)],
     actors=[{"id":"me","pos":[0.2,-0.6],"rot":20,"face":"worried","anim":"nervous","headTo":"cam"}],
     cam={"pos":[-0.6,1.7,2.4],"to":[-0.5,1.65,2.1],"look":[0.6,0.9,-1.0],"fov":58})
# 183 That's when I noticed something.
shot(183,**ATTICDARK,actors=[{"id":"me","pos":[0,-1.0],"rot":0,"face":"surprised","anim":"idle","headUp":-20}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 188 In every little piece, there was a face.
shot(188,**ATTICDARK,props=[P("shards",0,0,-1.2,interior=True,r=1.0,n=24),P("mirror",0,0.55,-1.6,interior=True,w=0.7,h=0.9,broken=True,face=True,rot=0)],
     cam={"pos":[0,0.8,0.6],"to":[0,0.7,0.0],"look":[0,0.55,-1.6],"fov":50})
# 196 And it wasn't mine.
shot(196,**ATTICDARK,props=[P("mirror",0,0.55,-1.6,interior=True,w=0.7,h=0.9,broken=True,face=True)],
     actors=[{"id":"me","pos":[0.9,0.2],"rot":-30,"face":"scared","anim":"scared"}],cam={"on":"me","shot":"close","angle":0,"push":1})
story={"title":"Bad Luck Is Real 🪞","time":"day","tail":1.6,"cast":cast,"world":world,"shots":S}
json.dump(story,open(sys.argv[1] if len(sys.argv)>1 else "story.json","w"),indent=1,ensure_ascii=False)
print(len(S),"shots")
