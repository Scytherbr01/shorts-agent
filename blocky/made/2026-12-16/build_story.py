import json, sys
SH="#1b1528"
cast={
 "me":{"shirt":"#2fb0a8","pants":"#2b3a55","hair":"short","hairColor":"#6b3f1f","freckles":True,"scale":0.85},
 "dog":{"kind":"dog"},
 "walker":{"skin":"#e0ac7e","shirt":"#46a35b","pants":"#3a2e26","hair":"short","hairColor":"#2a1d14"},
 "walkerSh":{"shadow":True,"hair":"spiky","scale":1.15},
 "patel":{"skin":"#a86e45","shirt":"#e07a3b","pants":"#2b3a55","hair":"short","hairColor":"#1d1a1a","mustache":True,"glasses":True},
 "spider":{"kind":"spider","scale":1.0},
 "realSpider":{"kind":"spider","scale":0.16,"shadowColor":"#3a2a1a","shadowGlow":"#000000","eyeColor":"#ffffff","opacity":1},
 "kim":{"skin":"#f2c79b","shirt":"#c46a9a","pants":"#5a4a6a","hair":"bun","hairColor":"#d6d6d6","glasses":True,"scale":0.9},
 "kimSh":{"shadow":True,"hair":"bun","scale":0.95,"eyeColor":"#9fd8ff"},
 "gus":{"skin":"#f2c79b","shirt":"#8e5bd0","pants":"#2b3a55","hair":"curly","hairColor":"#c0642a"},
 "gusSh":{"shadow":True,"hair":"spiky","scale":1.1,"eyeColor":"#ff7a3a"},
 "lila":{"skin":"#8d5a3a","shirt":"#f2c230","pants":"#2b3a55","hair":"pigtails","hairColor":"#1d1a1a","scale":0.8},
 "lilaSh":{"shadow":True,"hair":"pigtails","scale":0.95},
 "sh5":{"shadow":True,"hair":"spiky","scale":1.3},
 "sh6":{"shadow":True,"hair":"long","scale":1.0,"eyeColor":"#ff7a3a"},
 "big":{"shadow":True,"hair":"spiky","scale":1.45,"eyeColor":"#ff8a3a"},
}
north=[("h1",-36),("h2",-27),("h3",-18),("h4",-9),("home",0),("h5",9),("h6",18),("h7",27),("h8",36)]
south=[("s1",-27),("s2",-18),("s3",-9),("s4",0),("s5",9),("s6",18),("s7",27)]
houses=[{"id":i,"x":x,"side":"n"} for i,x in north]+[{"id":i,"x":x,"side":"s"} for i,x in south]
for h in houses:
    if h["id"]=="home": h.update(color="#c98b52",roof="#3d4a5a",doorColor="#2f5d8a")
    if h["id"]=="s3": h.update(sign="BAKERY",awning="#c0392b",counter=True)
world={"houses":houses,"tower":[-47,0],"trees":[[-42,-11],[42,-11],[-40,11],[40,11]]}
S=[]
def shot(at, **k): k["at"]=at; S.append(k)
K=dict(set="kitchen",time="night")
# 0 In this world, your biggest fear follows you
shot(0, time="day", actors=[{"id":"walker","pos":[0,-5.5],"walkTo":[0,-1.5],"face":"worried","walkEase":False},{"id":"walkerSh","pos":[0.6,-7.4],"walkTo":[0.6,-3.4],"face":"neutral","walkEase":False}],
     cam={"pos":[1.5,2.6,5.0],"to":[1.2,2.4,3.6],"look":[0.2,2.0,-4.5],"lookTo":[0.2,2.0,-1.8],"fov":50})
# 8 wherever you go.
shot(8, time="day", actors=[{"id":"walker","pos":[-6,0],"walkTo":[0,0],"face":"worried","walkEase":False},{"id":"walkerSh","pos":[-8.2,0],"walkTo":[-2.2,0],"face":"neutral","walkEase":False}],
     cam={"pos":[-6,1.6,5.5],"to":[0,1.6,5.5],"look":[-6.5,1.8,0],"lookTo":[-0.5,1.8,0],"fov":50})
# 11 It walks right behind you,
shot(11, time="day", actors=[{"id":"walker","pos":[0,-1.0],"rot":0,"face":"nervous" if False else "worried","anim":"nervous"},{"id":"walkerSh","pos":[0.7,-2.4],"rot":0,"face":"neutral","anim":"idle"}],
     cam={"pos":[-0.6,2.6,3.4],"to":[-0.4,2.7,2.6],"look":[0.3,2.4,-1.6],"fov":50})
# 16 as a shadow with glowing eyes.
shot(16, time="dusk", actors=[{"id":"walkerSh","pos":[0.7,-2.4],"rot":0,"face":"neutral","anim":"idle"}], cam={"on":"walkerSh","shot":"close","angle":0,"push":1})
# 22 Mr. Patel is scared of spiders.
shot(22, time="day", actors=[{"id":"patel","pos":[3,-4.6],"rot":0,"face":"scared","anim":"nervous"}], cam={"on":"patel","shot":"close","angle":10,"push":1})
# 28 So a shadow spider the size of a dog
shot(28, time="day", actors=[{"id":"spider","pos":[3,-3.0],"rot":-20,"anim":"lookAround"},{"id":"patel","pos":[4.3,-4.8],"rot":-10,"face":"worried","anim":"nervous"}], cam={"pos":[2.4,2.3,2.6],"to":[2.6,2.1,1.8],"look":[3.5,1.3,-3.6],"fov":50})
# 37 follows him to the bakery every morning.
shot(37, time="dawn", actors=[{"id":"patel","pos":[2,-1.0],"walkTo":[-4.0,1.6],"face":"worried","walkEase":False},{"id":"spider","pos":[4.0,0.8],"walkTo":[-1.8,2.8],"walkEase":False}],
     cam={"pos":[-9.5,2.8,5.4],"to":[-9.0,2.6,5.0],"look":[1.0,1.4,-0.6],"lookTo":[-5.5,1.4,2.2],"fov":52})
# 44 Old Mrs. Kim is scared of being alone.
shot(44, time="day", actors=[{"id":"kim","pos":[9,-4.8],"rot":0,"face":"sad","anim":"holdBoth"}], cam={"on":"kim","shot":"medium","angle":10,"push":1})
# 52 Her shadow holds her hand when she crosses the street.
shot(52, time="day", actors=[{"id":"kim","pos":[-0.5,-4.2],"walkTo":[-0.5,1.0],"face":"happy","walkEase":False},{"id":"kimSh","pos":[0.55,-4.2],"walkTo":[0.55,1.0],"face":"happy","walkEase":False}],
     cam={"pos":[0.2,2.2,6.0],"to":[0.2,2.0,4.6],"look":[0,1.6,-3.5],"lookTo":[0,1.6,0.6],"fov":50})
# 62 And the bigger your fear gets,
shot(62, time="dusk", actors=[{"id":"gus","pos":[-9,-3.2],"rot":0,"face":"scared","anim":"scared"},{"id":"gusSh","pos":[-8.2,-4.8],"rot":0,"face":"angry","scale":1.1,"scaleTo":1.5,"scaleStart":0.4,"scaleDur":1.4}],
     cam={"pos":[-9.4,2.4,2.6],"to":[-9.4,2.4,2.0],"look":[-8.8,2.4,-4.0],"fov":52})
# 68 the bigger your shadow grows.
shot(68, time="dusk", actors=[{"id":"gus","pos":[-9,-3.2],"rot":0,"face":"scared","anim":"scared"},{"id":"gusSh","pos":[-8.2,-4.8],"rot":0,"face":"angry","scale":1.5,"scaleTo":2.4,"scaleStart":0.1,"scaleDur":1.6}],
     cam={"pos":[-9.6,0.6,3.6],"to":[-9.6,0.8,4.4],"look":[-8.6,3.0,-4.0],"lookTo":[-8.6,4.2,-4.0],"fov":55})
# 73 There's only one rule.
shot(73, time="dusk", crowd={"n":10,"center":[2,0],"spread":[9,3.0],"faces":["neutral","worried"],"anims":["idle","lookAround"],"seed":11,"look":[0,8]},
     actors=[{"id":"kim","pos":[-3,1.0],"rot":0,"face":"happy"},{"id":"kimSh","pos":[-2.0,0.4],"rot":0,"face":"happy"},{"id":"spider","pos":[6,1.5],"rot":30},{"id":"sh5","pos":[1,-2.5],"rot":0}],
     cam={"pos":[-20,10,6],"to":[-15,8,6],"look":[0,0,0],"lookTo":[3,0,0],"fov":50})
# 77 Never look your shadow in the eyes.
shot(77, time="dusk", actors=[{"id":"gus","pos":[0,-3.2],"rot":0,"face":"scared","anim":"facepalm"},{"id":"gusSh","pos":[0.6,-4.6],"rot":0,"face":"angry","anim":"lean","scale":1.3}],
     cam={"pos":[-0.2,2.8,2.6],"to":[-0.1,2.9,1.9],"look":[0.3,2.8,-4.0],"fov":52})
# 84 Here's the weird part.
shot(84, time="night", cam={"pos":[3,6,5],"to":[1,5,4],"look":[-4,0,-3],"lookTo":[-6,0,-3],"fov":50})
# 88 When you stop being scared of something,
shot(88, time="day", actors=[{"id":"lila","pos":[18,-3.2],"rot":0,"faceAt":[[0,"worried"],[0.9,"grin"]],"anim":"hips"},{"id":"lilaSh","pos":[18.8,-4.6],"rot":0,"face":"sad"}],
     cam={"on":"lila","shot":"full","angle":5,"push":1,"dist":0.9})
# 95 your shadow fades away.
shot(95, time="day", actors=[{"id":"lila","pos":[18,-3.2],"rot":0,"face":"grin","anim":"cheer"},{"id":"lilaSh","pos":[18.8,-4.6],"rot":0,"face":"sad","fadeTo":0,"fadeStart":0.2,"fadeDur":1.3}],
     cam={"pos":[18.5,2.0,2.6],"to":[18.5,2.0,2.2],"look":[18.5,1.8,-4.0],"fov":52})
# 99 Mr. Patel's spider got smaller
shot(99, time="day", actors=[{"id":"patel","pos":[3.5,-4.6],"rot":-15,"face":"grin","anim":"hips"},{"id":"spider","pos":[2.2,-3.2],"rot":20,"scale":1.0,"scaleTo":0.35,"scaleStart":0.4,"scaleDur":1.6}],
     cam={"pos":[2.6,2.0,2.8],"to":[2.6,1.8,2.2],"look":[2.8,1.0,-3.8],"fov":52})
# 104 every time he rescued a real one from the bathtub.
shot(104, **{"set":"kitchen","time":"day"}, actors=[{"id":"patel","pos":[-0.3,-1.4],"rot":0,"face":"happy","anim":"offer","talk":False},{"id":"realSpider","pos":[0.2,0.4],"y":1.55,"rot":20,"anim":"lookAround"}],
     cam={"pos":[0.4,2.4,3.8],"to":[0.3,2.3,3.2],"look":[0,1.9,-0.4],"fov":50})
# 114 Me?
shot(114, time="day", actors=[{"id":"me","pos":[-1.2,-5.0],"rot":0,"face":"happy","anim":"wave","talk":True}], cam={"on":"me","shot":"close","angle":10,"push":1})
# 115 I'm the only kid in town with no shadow at all.
shot(115, time="day", actors=[{"id":"me","pos":[0,-1.0],"walkTo":[0,0.6],"face":"grin","walkEase":False},
     {"id":"walker","pos":[-2.6,-1.6],"walkTo":[-2.6,0.4],"face":"worried","walkEase":False},{"id":"walkerSh","pos":[-2.1,-3.2],"walkTo":[-2.1,-1.2],"face":"neutral","walkEase":False},
     {"id":"kim","pos":[2.6,-1.6],"walkTo":[2.6,0.4],"face":"happy","walkEase":False},{"id":"kimSh","pos":[3.5,-1.8],"walkTo":[3.5,0.2],"face":"happy","walkEase":False}],
     cam={"pos":[0,2.6,5.6],"to":[0,2.4,5.0],"look":[0,1.6,-0.8],"fov":58})
# 126 Everyone thinks I'm the bravest kid alive.
shot(126, time="day", actors=[{"id":"me","pos":[0,0.5],"rot":0,"face":"smug","anim":"hips"}],
     crowd={"n":8,"center":[0,-2.6],"spread":[4,0.8],"faces":["happy","grin"],"anims":["cheer","wave"],"seed":4,"look":[0,0.5]},
     cam={"pos":[0,2.0,5.2],"to":[0,1.9,4.4],"look":[0,1.6,-0.8],"fov":55})
# 133 The truth is, I've just never been scared of anything.
shot(133, time="day", actors=[{"id":"me","pos":[0,0.5],"rot":0,"face":"happy","anim":"shrug","talk":True}], cam={"on":"me","shot":"close","angle":-15,"push":1})
# 143 Until last night.
shot(143, time="night", lanterns={"*":"on"}, cam={"on":"house:home","shot":"wide","angle":10,"push":1})
# 146 I woke up,
shot(146, **K, actors=[{"id":"me","pos":[0.9,1.8],"rot":-10,"faceAt":[[0,"sleepy"],[0.5,"surprised"]],"anim":"idle"}], cam={"on":"me","shot":"close","angle":0,"push":1})
# 150 and every lantern on our street had gone out.
shot(150, time="night", lanterns={"*":{"mode":"goOff","at":0.3,"stagger":0.18}}, cam={"pos":[-14,3.0,3.5],"to":[-11,3.0,3.5],"look":[0,2.2,-6],"lookTo":[4,2.2,-6],"fov":50})
# 158 Every shadow in town was standing outside my house.
SHADOWS=[("walkerSh",-3.2,1.2),("kimSh",-1.6,2.2),("sh5",0,1.0),("gusSh",1.6,2.4),("lilaSh",3.0,1.4),("sh6",-0.6,3.6)]
def shadows(face="neutral"):
    return [{"id":i,"pos":[x,z],"faceTo":[0,-6],"face":face} for i,x,z in SHADOWS]+[{"id":"spider","pos":[2.0,0.0],"faceTo":[0,-6]}]
shot(158, time="night", lanterns={"*":"off"}, actors=shadows(),
     cam={"pos":[0,3.4,-4.4],"to":[0,3.0,-3.8],"look":[0,1.8,3.0],"fov":55})
# 167 Not following their owners.
shot(167, time="night", lanterns={"*":"off"}, actors=shadows()+[{"id":"kim","pos":[-12,5.0],"rot":180,"face":"worried","anim":"nervous"},{"id":"patel","pos":[-10.5,5.0],"rot":180,"face":"scared","anim":"nervous"}],
     cam={"pos":[-12,2.4,-3.5],"to":[-9,2.4,-3.5],"look":[-11,1.6,5],"lookTo":[-1,1.6,2],"fov":52})
# 171 Watching me.
shot(171, time="night", lanterns={"*":"off"}, actors=shadows("angry"), cam={"pos":[0,2.8,-2.4],"to":[0,2.8,-1.4],"look":[-0.6,2.6,3.6],"fov":50})
# 173 Then my dog started growling at something behind me.
shot(173, **K, actors=[{"id":"me","pos":[0.6,2.4],"rot":0,"face":"worried","anim":"nervous"},{"id":"dog","pos":[2.0,2.6],"rot":-150,"anim":"tilt"}],
     cam={"pos":[1.2,1.9,6.4],"to":[1.2,1.8,5.6],"look":[1.0,1.2,1.6],"fov":50})
# 182 And for the first time in my life,
shot(182, **K, actors=[{"id":"me","pos":[0.6,2.4],"rot":0,"face":"scared","anim":"scared"}], cam={"on":"me","shot":"close","angle":0,"push":1})
# 190 I felt cold breath on my neck.
shot(190, **K, actors=[{"id":"me","pos":[0.6,2.4],"rot":0,"face":"scared","anim":"scared"},{"id":"big","pos":[0.9,0.9],"rot":0,"face":"neutral","anim":"lean","opacity":0.85}],
     cam={"pos":[0.4,2.5,5.4],"to":[0.4,2.6,4.8],"look":[0.7,2.6,1.4],"fov":45,"shake":2})
# 197 So I turned around,
shot(197, **K, actors=[{"id":"me","pos":[0.6,2.6],"rot":180,"face":"scared","anim":"scared"},{"id":"big","pos":[0.6,0.6],"rot":0,"face":"neutral","anim":"idle"}],
     cam={"pos":[1.4,2.0,5.4],"to":[1.2,2.1,4.8],"look":[0.6,2.9,0.6],"fov":50})
# 202 and looked it right in the eyes.
shot(202, **K, actors=[{"id":"big","pos":[0.6,0.6],"rot":0,"faceAt":[[0,"neutral"],[1.3,"angry"]],"anim":"idle"}], cam={"on":"big","shot":"extreme","angle":0,"push":1})
story={"title":"Your Fear Walks Behind You 👻","time":"day","tail":1.6,"cast":cast,"world":world,"shots":S}
json.dump(story,open(sys.argv[1] if len(sys.argv)>1 else "story.json","w"),indent=1,ensure_ascii=False)
print(len(S),"shots")
