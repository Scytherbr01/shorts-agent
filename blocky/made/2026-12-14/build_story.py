import json, sys
HN=-4.8
cast={
 "me":{"shirt":"#e0a63b","pants":"#2b3a55","hair":"spiky","hairColor":"#b5521f","freckles":True,"scale":0.85},
 "sis":{"shirt":"#e88ab8","pants":"#7a4a9c","hair":"pigtails","hairColor":"#b5521f","blush":True,"scale":0.55},
 "mom":{"shirt":"#3b8be0","pants":"#3a2e26","hair":"long","hairColor":"#b5521f","blush":True},
 "mayor":{"shirt":"#f4f1ea","vest":"#8e2a2a","pants":"#222222","hat":"top","mustache":True,"hairColor":"#6b6b6b","hair":"short","scale":1.05},
 "teacher":{"skin":"#c68a5c","shirt":"#46a35b","pants":"#3a2e26","hair":"bun","hairColor":"#1d1a1a","glasses":True},
 "ruby":{"shirt":"#f0ece2","apron":True,"pants":"#555555","hair":"long","hairColor":"#a83a1a","blush":True},
 "neighbor":{"skin":"#e0ac7e","shirt":"#2fb0a8","pants":"#3a2e26","hat":"cap","hatColor":"#d94a4a","hair":"short"},
}
north=[("h1",-36),("h2",-27),("h3",-18),("h4",-9),("home",0),("h5",9),("h6",18),("h7",27),("h8",36)]
south=[("s1",-27),("s2",-18),("bakery",-9),("s3",0),("s4",9),("s5",18),("s6",27)]
houses=[{"id":i,"x":x,"side":"n","lantern":False} for i,x in north]+[{"id":i,"x":x,"side":"s","lantern":False} for i,x in south]
for h in houses:
    if h["id"]=="bakery": h.update(sign="BAKERY",awning="#c0392b",counter=True,color="#d6c3a0",roof="#6d2f22",windows=[])
    if h["id"]=="home": h.update(color="#c98b52",roof="#3d4a5a",doorColor="#2f5d8a")
world={"houses":houses,"tower":[-47,0],"trees":[[-42,-11],[42,-11],[-40,11],[40,11]]}
S=[]
def shot(at, **k): k["at"]=at; S.append(k)
rains=lambda pts,rate=2: [{"on":[x,z],"rate":rate,"spread":0.6,"seed":i+3} for i,(x,z) in enumerate(pts)]
shot(0, time="day", crowd={"n":14,"center":[-4,0.5],"spread":[13,2.6],"faces":["happy","grin","happy"],"anims":["idle","wave","cheer","lookAround"],"seed":5,"look":[0,0]},
     coinRain=rains([(-12,1),(-6,-1),(-1,2),(3,0),(-9,2.5)],1.5), cam={"pos":[-30,9,5],"to":[-15,5.5,3],"look":[-4,2,-5],"lookTo":[2,2.2,-6],"fov":50})
shot(9, time="day", actors=[{"id":"neighbor","pos":[2,-2],"rot":20,"headUp":35,"face":"surprised"}], coinRain=[{"on":"neighbor","rate":2,"start":0.4,"spread":0.3}], cam={"on":"neighbor","shot":"full","angle":10,"shot_":"","y":-0.8,"push":1})
shot(16, time="day", actors=[{"id":"neighbor","pos":[2,-2],"rot":20,"faceAt":[[0,"happy"],[0.85,"shocked"],[1.3,"grin"]]}], coinRain=[{"on":"neighbor","rate":1,"start":0.1,"dur":0.1,"spread":0.05}], cam={"on":"neighbor","shot":"close","angle":0,"y":0.3})
shot(20, time="day", crowd={"n":12,"center":[-6,0],"spread":[3,2],"faces":["grin","happy"],"anims":["cheer","wave","jump"],"seed":8,"look":"cam"}, coinRain=rains([(-7,-1),(-5,1),(-6,0.5)],3), cam={"pos":[-6,3.2,8.5],"to":[-6,3.0,7],"look":[-6,1.8,-1],"fov":52})
shot(26, time="day", actors=[{"id":"mayor","pos":[-38,0],"faceTo":[-36.6,4.4],"face":"grin","anim":"wave"}], crowd={"n":12,"center":[-33,0],"spread":[2.5,3],"faces":["happy","grin"],"anims":["wave","cheer","point"],"seed":11,"look":[-38,0]},
     coinRain=[{"on":"mayor","rate":8,"spread":0.4}], cam={"pos":[-36.6,2.8,4.4],"to":[-37,2.7,3.6],"look":[-38,2.2,0],"fov":48})
shot(31, time="day", actors=[{"id":"mayor","pos":[-38,0],"y":1.0,"rot":90,"face":"grin","anim":"armsUp"}], props=[{"type":"coinPile","pos":[-38,0,0],"size":2}], coinRain=[{"on":"mayor","rate":12,"spread":0.5}], cam={"pos":[-32,0.6,2.5],"to":[-32.5,1.2,3],"look":[-38,2.6,0],"fov":50})
shot(39, time="day", actors=[{"id":"teacher","pos":[10,-4.2],"rot":25,"face":"happy","anim":"pointUp","talk":False}], crowd={"n":8,"center":[9.5,-0.6],"spread":[2.0,0.7],"faces":["happy","grin"],"anims":["wave","armsUp","idle"],"seed":13,"look":[10,-4.2]},
     coinRain=[{"on":"teacher","rate":6,"spread":0.4}], cam={"pos":[12.8,2.4,-1.9],"to":[12.4,2.3,-2.2],"look":[10,1.9,-4.2],"fov":52})
shot(50, time="day", actors=[{"id":"ruby","pos":[-10.4,5.0],"rot":180,"face":"happy","anim":"wave","hold":{"type":"bread","n":1}}], cam={"on":"ruby","shot":"medium","angle":20,"push":1})
shot(55, time="day", actors=[{"id":"ruby","pos":[-10.4,5.0],"rot":180,"face":"grin","anim":"armsUp"}], crowd={"n":8,"center":[-9,-3.4],"spread":[3,0.8],"faces":["happy","grin"],"anims":["wave","cheer"],"seed":15,"look":[-10.4,5]},
     coinRain=[{"on":"ruby","rate":7,"spread":0.4}], cam={"pos":[-7.5,5.8,-5.6],"to":[-8.2,5.4,-5.3],"look":[-10.2,1.6,4.8],"fov":48})
shot(66, time="dusk", cam={"pos":[-22,0.8,0.5],"to":[-22,4.5,0.5],"look":[8,3,-4],"fov":48})
shot(70, time="dusk", actors=[{"id":"neighbor","pos":[1,-3],"rot":0,"face":"worried","anim":"facepalm"}], cam={"on":"neighbor","shot":"close","angle":0,"push":1})
shot(75, time="dusk", actors=[{"id":"neighbor","pos":[1,-3],"rot":0,"face":"smug","talk":True,"anim":"hips"}], props=[{"type":"coinPile","pos":[2.6,0,-3.3],"size":1.0}], cam={"pos":[2.4,2.0,1.6],"to":[2.4,1.9,1.0],"look":[2.0,1.2,-3.2]})
shot(78, time="dusk", actors=[{"id":"neighbor","pos":[1,-3],"rot":0,"face":"shocked","anim":"scared"}], props=[{"type":"coinPile","pos":[2.6,0,-3.3],"size":1.0,"color":"#8c8a86"}], cam={"pos":[2.4,2.0,1.0],"to":[2.4,1.9,0.6],"look":[2.0,1.2,-3.2],"shake":2})
shot(85, time="night", actors=[{"id":"me","pos":[1.0,-3.2],"rot":0,"face":"suspicious","talk":True}], cam={"on":"me","shot":"close","angle":0,"push":1})
shot(89, time="day", coinRain=rains([(0,-6),(2,-8),(-2,-7),(1,-4),(-1,-9)],2.5), cam={"pos":[0,0.6,-2.5],"to":[0,0.7,-3],"look":[0,9,-7],"fov":60})
shot(96, time="dawn", hideWorld=True, props=[{"type":"coinPile","pos":[x,0,z],"size":1.5,"seed":x*3+z} for x,z in [(-8,-4),(-2,-6),(5,-4),(10,-7),(-12,-7)]], coinRain=rains([(-8,-4),(5,-4),(-2,-6)],2), cam={"pos":[-14,2.2,0],"to":[4,2.6,0],"look":[-4,1,-8],"lookTo":[8,1,-8]})
shot(106, time="day", actors=[{"id":"me","pos":[1.0,-3.2],"rot":0,"face":"grin","anim":"wave"}], cam={"on":"me","shot":"close","angle":10,"push":1})
shot(107, time="day", actors=[{"id":"me","pos":[1.0,-3.2],"rot":0,"face":"smug","anim":"hips","talk":True}], cam={"on":"me","shot":"medium","angle":-15,"push":1})
shot(112, time="day", actors=[{"id":"me","pos":[1.0,-3.2],"rot":0,"face":"sad"},{"id":"neighbor","pos":[-6,-0.5],"walkTo":[6,-0.5],"face":"neutral"},{"id":"teacher","pos":[7,0.6],"walkTo":[-5,0.6],"face":"neutral"}], cam={"pos":[1.0,2.3,3.2],"to":[1.0,2.2,2.6],"look":[1.0,1.6,-3.2],"fov":50})
shot(118, time="day", actors=[{"id":"neighbor","pos":[-1.2,-1.0],"faceTo":[1,-3.2],"face":"neutral","anim":"point","talk":True},{"id":"me","pos":[1.0,-3.2],"faceTo":[-1.2,-1.0],"face":"sad"}], cam={"pos":[-0.2,2.2,3.8],"to":[-0.2,2.1,3.2],"look":[0,1.5,-2.1],"fov":55})
shot(124, time="dusk", actors=[{"id":"me","pos":[1.0,-3.2],"rot":0,"face":"sad","anim":"shrug"}], cam={"on":"me","shot":"full","angle":0,"push":-1})
shot(131, time="night", set="kitchen", actors=[{"id":"sis","pos":[0.9,2.0],"rot":-40,"face":"happy"},{"id":"me","pos":[-0.9,2.1],"rot":40,"face":"neutral"},{"id":"mom","pos":[0,-1.6],"rot":0,"face":"happy","anim":"holdBoth"}], cam={"pos":[0,2.4,8],"to":[0,2.2,7],"look":[0,1.2,1.5],"fov":50})
shot(142, time="night", set="kitchen", actors=[{"id":"sis","pos":[0.9,2.0],"rot":-40,"face":"grin","anim":"point","talk":True},{"id":"me","pos":[-0.9,2.1],"rot":40,"face":"surprised"}], cam={"on":"sis","shot":"close","angle":-10,"push":1})
shot(149, time="night", set="kitchen", actors=[{"id":"me","pos":[-0.9,2.1],"rot":40,"faceAt":[[0,"surprised"],[1.0,"shocked"],[1.6,"grin"]]}], coinRain=[{"on":"me","rate":1,"start":0.3,"dur":0.1,"spread":0.05}], cam={"on":"me","shot":"close","angle":0,"y":0.2})
shot(158, time="night", set="kitchen", actors=[{"id":"me","pos":[-0.9,2.1],"rot":40,"face":"happy","anim":"armsUp"},{"id":"sis","pos":[0.9,2.0],"rot":-40,"face":"happy","anim":"cheer"}], coinRain=[{"on":"me","rate":1.5,"spread":0.3}], cam={"pos":[0,2.0,6.5],"to":[0,1.8,5.6],"look":[0,1.0,2],"fov":48})
shot(168, time="night", set="kitchen", actors=[{"id":"me","pos":[-0.45,2.1],"rot":60,"face":"happy"},{"id":"sis","pos":[0.45,2.0],"rot":-60,"face":"happy","anim":"armsUp"}], cam={"pos":[0,1.9,5.9],"to":[0,1.8,5.4],"look":[0,1.3,2.0],"fov":48})
shot(175, time="night", coinRain=[{"on":[-1,-4.5],"rate":8,"spread":3}], cam={"on":"house:home","shot":"wide","angle":10,"push":1})
shot(181, time="night", set="kitchen", actors=[{"id":"sis","pos":[0.9,2.0],"rot":-20,"face":"sleepy","talk":True}], coinRain=[{"on":[-0.6,2.3],"rate":3,"spread":0.6}], cam={"on":"sis","shot":"close","angle":-25,"push":1})
shot(185, time="dawn", actors=[{"id":"me","pos":[-1.2,-4.4],"y":1.6,"rot":0,"face":"shocked","anim":"armsUp"}], props=[{"type":"coinPile","pos":[-1.2,0,-5.2],"size":2.6}], cam={"pos":[3,3.5,4],"to":[2,3.0,2.5],"look":[-1,1.8,-5.5],"fov":50})
shot(193, time="dawn", crowd={"n":10,"center":[-4,-0.5],"spread":[3,1.6],"faces":["happy","grin","surprised"],"anims":["wave","cheer","point","idle"],"seed":21,"look":"cam"}, cam={"pos":[-4,2.4,5.5],"to":[-4,2.5,4.2],"look":[-4,1.6,-1],"fov":52})
shot(201, time="dawn", actors=[{"id":"sis","pos":[0.3,-5.6],"rot":10,"face":"smug","anim":"hips"},{"id":"me","pos":[-1.0,-5.4],"rot":10,"face":"grin"}], props=[{"type":"coinPile","pos":[-3.2,0,-5.6],"size":1.4}], crowd={"n":18,"center":[9,-3.6],"spread":[8,0.35],"faces":["happy","grin","neutral"],"anims":["idle","wave","lookAround"],"seed":30,"look":[0,-5.6]}, cam={"pos":[6,4.5,1.8],"to":[5,4.0,1.2],"look":[0,1.4,-5],"fov":50})
shot(209, time="dawn", actors=[{"id":"sis","pos":[0.3,-5.6],"rot":10,"faceAt":[[0,"smug"],[1.2,"grin"]],"anim":"wave"}], coinRain=[{"on":"sis","rate":2,"start":0.8,"spread":0.3}], cam={"on":"sis","shot":"close","angle":0,"push":1})
story={"title":"Say My Name 💸","time":"day","tail":1.4,"cast":cast,"world":world,"shots":S}
json.dump(story,open(sys.argv[1] if len(sys.argv)>1 else "story.json","w"),indent=1,ensure_ascii=False)
print(len(S),"shots")
