import json, sys
# Only Three Words: everyone is born with a set number of words; the lantern by your door glows brighter the more you have left.
# New renderer features: lantern modes "dim" ({mode:"dim",level}) and "level" ({mode:"level",level,to,at,dur}); prop "book" (open notebook, open:false closed).
cast={
 "me":{"shirt":"#2fb0a8","pants":"#2b3a55","hair":"short","hairColor":"#6b3f1f","freckles":True,"scale":0.85},
 "baby":{"shirt":"#2fb0a8","pants":"#2b3a55","hair":"short","hairColor":"#6b3f1f","freckles":True,"scale":0.55},
 "biscuit":{"kind":"dog","fur":"#d9a25f","spot":"#f4efe6","scale":0.8},
 "mom":{"skin":"#f2c79b","shirt":"#e8413b","pants":"#2b3a55","hair":"long","hairColor":"#6b3f1f"},
 "bell":{"skin":"#f6d5b5","shirt":"#9b59b6","pants":"#3a2e46","hair":"bun","hairColor":"#c0703a","glasses":True},
 "otto":{"skin":"#e8b98f","shirt":"#5b8a4a","pants":"#444","hair":"short","hairColor":"#e6e6e6","mustache":True,"vest":True},
 "rosa":{"skin":"#a8693f","shirt":"#f4efe6","pants":"#3a2e26","hair":"bun","hairColor":"#1d1a1a","hat":"baker","apron":True},
 "doc":{"skin":"#8d5a3a","shirt":"#f4f4f4","pants":"#5a6a7a","hair":"short","hairColor":"#1d1a1a","glasses":True},
 "k1":{"skin":"#f6d5b5","shirt":"#f2c037","hair":"curly","hairColor":"#c0703a","scale":0.85},
 "k2":{"skin":"#a8693f","shirt":"#4cbf4f","hair":"short","hairColor":"#1d1a1a","scale":0.85},
 "k3":{"skin":"#e8b98f","shirt":"#f28c2a","hair":"pigtails","hairColor":"#8a4a2a","scale":0.85},
}
H=[]
def h(id,x,side,color,**o): d={"id":id,"x":x,"side":side,"color":color}; d.update(o); H.append(d)
h("home",0,"n","#6fa8c8",doorColor="#c0392b",roof="#3d4a5a")
h("bell",-9,"n","#c98b52",doorColor="#6b3f8a"); h("otto",9,"n","#b9a47e",doorColor="#2f5d8a",roof="#6d2f22"); h("n4",18,"n","#d9c27a"); h("n5",-18,"n","#c46a4a",roof="#4a3b33")
h("bakery",-9,"s","#e8c9a0",sign="BAKERY",awning="#c0392b",counter=True)
h("s2",0,"s","#b35a3c",roof="#5b3a28"); h("s3",9,"s","#a6784c"); h("s4",18,"s","#9c6b4e"); h("s5",-18,"s","#8f8f99")
world={"houses":H,"tower":[-40,0,90],"trees":[[-27,-9],[-27,9],[26,-10],[26,10]]}
S=[]
def P(t,x,y,z,**o): d={"type":t,"pos":[x,y,z]}; d.update(o); return d
MYPOST=P("lanternPost",-3.4,0,-5.4)
def shot(at,**k):
    k["at"]=at
    k.setdefault("time","dusk")
    L={"*":"on","bell":"off","otto":"pulse","props":{"mode":"dim","level":0.4}}
    L.update(k.get("lanterns",{})); k["lanterns"]=L
    S.append(k)
K=dict(set="kitchen"); BR=dict(set="bedroom")

# 0 In this world,
shot(0,cam={"pos":[-7,3.2,4.5],"to":[-4,3.4,4.5],"look":[4,2.4,-7],"fov":62})
# 3 everyone is born with a set number of words
shot(3,actors=[{"id":"k1","pos":[18.2,-4.6],"rot":0,"face":"happy","anim":"wave"}],cam={"on":"k1","shot":"close","angle":10,"push":1})
# 12 for their whole life.
shot(12,actors=[{"id":"otto","pos":[9.2,-4.6],"rot":0,"face":"happy","anim":"idle"},{"id":"k2","pos":[10.4,-4.2],"rot":-20,"face":"happy","anim":"idle"}],
     cam={"on":"otto","shot":"medium","angle":10,"push":1})
# 16 The lantern by your front door
shot(16,cam={"pos":[18.6,2.7,-3.6],"to":[18.4,2.65,-4.4],"look":[18.05,2.5,-6.6],"fov":50})
# 22 glows brighter the more words you have left.
shot(22,lanterns={"n4":{"mode":"level","level":0.12,"to":1,"at":0.2,"dur":2.0}},
     actors=[{"id":"k1","pos":[17.2,-4.6],"rot":20,"face":"surprised","anim":"idle","headUp":-20}],
     cam={"pos":[16.4,2.0,-0.8],"to":[16.4,2.1,-1.4],"look":[17.6,2.0,-6],"fov":56})
# 30 Mrs. Bell talked so much
shot(30,actors=[{"id":"bell","pos":[-9.4,-4.6],"rot":10,"face":"grin","anim":"shrug","talk":True}],cam={"on":"bell","shot":"close","angle":15,"push":1})
# 36 that her lantern went dark when she was thirty.
shot(36,lanterns={"bell":{"mode":"goOff","at":0.6}},cam={"pos":[-8.6,2.5,-3.4],"to":[-8.7,2.55,-4.0],"look":[-8.95,2.5,-6.6],"fov":52})
# 44 Now she writes notes for everything.
shot(44,actors=[{"id":"bell","pos":[-9.8,-4.4],"rot":50,"face":"happy","anim":"offer","hold":"note"},{"id":"k2","pos":[-8.2,-3.8],"rot":-110,"face":"suspicious","anim":"idle"}],
     cam={"pos":[-8.6,1.8,0.0],"to":[-8.7,1.8,-0.4],"look":[-9.0,1.3,-4.1],"fov":55})
# 50 Grandpa Otto saves his words,
shot(50,actors=[{"id":"otto","pos":[9.2,-4.6],"rot":0,"face":"smug","anim":"cross"}],cam={"on":"otto","shot":"close","angle":-15,"push":1})
# 55 so he only says one every birthday.
shot(55,**K,props=[P("cake",-0.6,1.6,0.1,candle=True,interior=True)],
     actors=[{"id":"otto","pos":[0,-1.4],"rot":0,"face":"happy","anim":"idle"},{"id":"k1","pos":[-1.6,0.4],"rot":120,"face":"grin","anim":"cheer"},{"id":"k3","pos":[1.6,0.4],"rot":-120,"face":"happy","anim":"cheer"}],
     cam={"pos":[0,3.2,4.8],"to":[0,3.1,4.3],"look":[0,1.6,-0.6],"fov":58})
# 62 Last year it was "Cake."
shot(62,**K,props=[P("cake",-0.6,1.6,0.1,candle=True,interior=True)],actors=[{"id":"otto","pos":[0,-1.4],"rot":0,"face":"grin","anim":"pointUp","talk":True}],
     cam={"on":"otto","shot":"close","angle":0,"push":1})
# 67 Baker Rosa sells bread just by pointing
shot(67,actors=[{"id":"rosa","pos":[-9.0,4.8],"rot":180,"face":"happy","anim":"point","hold":{"type":"bread","n":2}},{"id":"k2","pos":[-8.0,3.2],"rot":20,"face":"happy","anim":"idle"}],
     cam={"pos":[-9.6,2.0,0.4],"to":[-9.5,2.0,0.8],"look":[-8.8,1.4,4.6],"fov":56})
# 73 and smiling.
shot(73,actors=[{"id":"rosa","pos":[-9.0,4.8],"rot":180,"face":"grin","anim":"offer","hold":{"type":"bread","n":1}}],cam={"on":"rosa","shot":"close","angle":10,"push":1})
# 76 There's only one rule.
shot(76,actors=[{"id":"me","pos":[0.4,-4.6],"rot":0,"face":"neutral","anim":"pointUp"}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 80 You can never give your words to anyone else.
shot(80,props=[P("orb",-0.35,1.15,-3.4,color="#ffd36b",r=0.16)],
     actors=[{"id":"k1","pos":[-0.9,-3.6],"rot":80,"face":"happy","anim":"offer"},{"id":"k3","pos":[0.9,-3.6],"rot":-80,"face":"sad","anim":"shake"}],
     cam={"pos":[0,1.6,0.6],"to":[0,1.6,0.2],"look":[0,1.2,-3.6],"fov":55})
# 89 Here's the weird part.
shot(89,actors=[{"id":"me","pos":[0.4,-4.6],"rot":0,"face":"suspicious","anim":"lean"}],cam={"on":"me","shot":"close","angle":20,"push":1})
# 93 Nobody knows their exact number
shot(93,crowd={"n":10,"center":[-4,-1],"spread":[5,2],"faces":["worried","surprised","neutral"],"anims":["shrug","think","shrug"],"look":"cam"},
     cam={"pos":[-4,3.0,6.0],"to":[-4,2.8,5.0],"look":[-4,1.2,-1.5],"fov":60})
# 98 until they run out.
shot(98,lanterns={"n4":{"mode":"goOff","at":0.4}},actors=[{"id":"k2","pos":[17.4,-4.4],"rot":20,"faceAt":[[0,"neutral"],[0.5,"shocked"]],"anim":"scared"}],
     cam={"pos":[16.0,1.8,-0.4],"to":[16.0,1.9,-0.9],"look":[17.8,2.3,-6],"fov":60})
# 102 Me?
shot(102,actors=[{"id":"me","pos":[0.4,-4.6],"rot":0,"face":"happy","anim":"wave"}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 103 I knew mine on the day I was born.
shot(103,**BR,props=[P("bed",-2.4,0,-2.8,interior=True,color="#f2b8c6")],
     actors=[{"id":"mom","pos":[0.4,-1.2],"rot":10,"face":"happy","anim":"holdBoth","hold":{"type":"cloth","color":"#9fd3f0"}},{"id":"doc","pos":[1.8,-1.6],"rot":-30,"face":"happy","anim":"idle"}],
     cam={"pos":[0.8,1.9,3.6],"to":[0.8,1.9,3.2],"look":[0.9,1.4,-1.4],"fov":55})
# 112 My lantern barely glowed.
shot(112,time="night",props=[MYPOST],cam={"pos":[-2.0,1.9,-2.0],"to":[-2.2,1.85,-2.6],"look":[-2.8,1.8,-5.4],"fov":50})
# 116 The doctor said I had three words.
shot(116,**BR,props=[P("bed",-2.4,0,-2.8,interior=True,color="#f2b8c6")],actors=[{"id":"doc","pos":[0.6,-1.4],"rot":0,"face":"worried","anim":"pointUp","talk":True}],
     cam={"on":"doc","shot":"close","angle":10,"push":1})
# 123 Just three.
shot(123,**BR,actors=[{"id":"mom","pos":[0.2,-1.2],"rot":0,"face":"worried","anim":"holdBoth","hold":{"type":"cloth","color":"#9fd3f0"}}],cam={"on":"mom","shot":"close","angle":-10,"push":1})
# 125 I said "Mama" when I was one.
shot(125,**K,props=[P("bubble",0.5,1.9,1.1,text="MAMA",speech=True,size=1.1,interior=True,popAt=0.4)],
     actors=[{"id":"baby","pos":[0.4,0.9],"rot":-30,"face":"happy","anim":"armsUp"},{"id":"mom","pos":[1.6,-0.4],"rot":-20,"faceAt":[[0,"surprised"],[0.6,"grin"]],"anim":"cheer"}],
     cam={"pos":[-0.2,1.7,4.6],"to":[-0.1,1.6,4.0],"look":[0.7,1.4,0.2],"fov":58})
# 132 I said "Biscuit" when I got my dog.
shot(132,time="day",props=[P("bubble",0.1,2.2,-3.6,text="BISCUIT!",speech=True,size=1.2,popAt=0.3)],
     actors=[{"id":"me","pos":[0.2,-4.4],"rot":-10,"face":"grin","anim":"cheer"},{"id":"biscuit","pos":[1.4,-3.6],"rot":-60,"anim":"wag"}],
     cam={"pos":[0.4,1.6,0.4],"to":[0.4,1.6,0.0],"look":[0.5,1.2,-4],"fov":55})
# 140 That left one.
shot(140,time="night",props=[MYPOST],actors=[{"id":"me","pos":[-2.4,-4.4],"rot":-20,"face":"worried","anim":"pointUp"}],
     cam={"pos":[-1.6,1.4,-1.0],"to":[-1.7,1.4,-1.5],"look":[-2.6,1.4,-4.8],"fov":55})
# 143 Everyone on our street has been waiting ten years
shot(143,crowd={"n":14,"center":[0,1.8],"spread":[6,2.4],"faces":["surprised","happy","suspicious"],"anims":["idle","lean","point"],"look":[0,-4.4]},
     actors=[{"id":"me","pos":[0,-4.4],"rot":0,"face":"worried","anim":"nervous"}],
     cam={"pos":[1.6,5.0,-6.4],"to":[1.4,5.2,-6.6],"look":[0,0.8,2.4],"fov":60})
# 153 to hear what I'll say with it.
shot(153,actors=[{"id":"me","pos":[0,-4.4],"rot":0,"face":"worried","anim":"nervous"},{"id":"k1","pos":[-1.1,-3.4],"rot":120,"face":"suspicious","anim":"lean"},{"id":"k3","pos":[1.1,-3.4],"rot":-120,"face":"surprised","anim":"lean"}],
     cam={"pos":[0,1.5,0.4],"to":[0,1.5,-0.2],"look":[0,1.1,-4],"fov":55})
# 159 Kids follow me home
shot(159,time="day",actors=[{"id":"me","pos":[8,-1.0],"walkTo":[2.5,-1.4],"rot":-90,"face":"worried","anim":"run"},
     {"id":"k1","pos":[10.4,-0.4],"walkTo":[4.6,-0.8],"rot":-90,"face":"suspicious","anim":"run"},{"id":"k2","pos":[11.2,-1.8],"walkTo":[5.6,-2.0],"rot":-90,"face":"grin","anim":"run"},
     {"id":"k3","pos":[12.0,-0.8],"walkTo":[6.6,-1.0],"rot":-90,"face":"happy","anim":"run"}],
     cam={"pos":[1.4,1.8,4.4],"to":[1.0,1.8,4.0],"look":[5.6,1.0,-1.2],"fov":56})
# 163 in case I sneeze it out.
shot(163,time="day",actors=[{"id":"me","pos":[0.4,-1.6],"rot":10,"faceAt":[[0,"sleepy"],[0.9,"shocked"]],"anim":"facepalm"},
     {"id":"k1","pos":[-0.8,-2.8],"rot":30,"face":"surprised","anim":"lean"},{"id":"k2","pos":[1.6,-2.8],"rot":-20,"face":"surprised","anim":"lean"}],
     cam={"pos":[0.6,1.5,2.6],"to":[0.6,1.5,2.2],"look":[0.4,1.2,-2.2],"fov":55})
# 169 Then last night,
shot(169,time="night",cam={"pos":[-6,4,5.5],"to":[-4,4.2,5.5],"look":[2,2.6,-7],"fov":62})
# 172 Mom's lantern went dark.
shot(172,time="night",lanterns={"home":{"mode":"goOff","at":0.6}},cam={"pos":[0.6,2.5,-3.4],"to":[0.5,2.55,-4.0],"look":[0.05,2.5,-6.6],"fov":52})
BOOK={"type":"book","color":"#8a3b2a"}
# 176 I found her old notebook on the kitchen table.
shot(176,**K,time="night",props=[P("book",-0.5,1.61,0.3,color="#8a3b2a",interior=True)],actors=[{"id":"me","pos":[0,1.6],"rot":180,"face":"surprised","anim":"lean"}],
     cam={"pos":[1.8,2.4,-2.6],"to":[1.6,2.3,-2.3],"look":[-0.3,1.5,0.8],"fov":55})
# 185 She had counted every word she ever spent.
shot(185,**K,time="night",props=[P("book",-0.5,1.61,0.3,color="#8a3b2a",interior=True)],cam={"pos":[-0.5,3.0,1.4],"to":[-0.5,2.5,1.0],"look":[-0.5,1.6,0.25],"fov":50})
# 193 Almost all of them were bedtime stories.
shot(193,**BR,time="night",props=[P("bed",0,0,-2.8,interior=True,color="#2fb0a8")],
     actors=[{"id":"baby","pos":[0,-1.5],"y":0.62,"rot":0,"face":"sleepy","anim":"lie"},{"id":"mom","pos":[1.5,-2.2],"rot":-70,"face":"happy","anim":"hold","hold":BOOK,"talk":True}],
     cam={"pos":[-1.6,2.4,1.6],"to":[-1.4,2.3,1.2],"look":[0.6,1.0,-2.6],"fov":55})
# 200 For me.
shot(200,**K,time="night",actors=[{"id":"me","pos":[0,1.4],"rot":0,"face":"surprised","anim":"hold","hold":BOOK}],cam={"on":"me","shot":"close","angle":0,"push":1})
# 202 She knew they would run out,
shot(202,**BR,time="night",props=[P("bed",0,0,-2.8,interior=True,color="#2fb0a8")],
     actors=[{"id":"mom","pos":[1.5,-2.2],"rot":-60,"face":"happy","anim":"hold","hold":BOOK,"talk":True}],cam={"on":"mom","shot":"close","angle":-20,"push":1})
# 208 and she kept reading anyway.
shot(208,**BR,time="night",props=[P("bed",0,0,-2.8,interior=True,color="#2fb0a8")],
     actors=[{"id":"baby","pos":[0,-1.5],"y":0.62,"rot":0,"face":"sleepy","anim":"lie"},{"id":"mom","pos":[1.5,-2.2],"rot":-70,"face":"happy","anim":"hold","hold":BOOK,"talk":True}],
     cam={"pos":[-0.4,2.8,2.4],"to":[-0.8,3.2,3.2],"look":[0.6,1.0,-2.4],"fov":55})
# 213 This morning she left me a note.
shot(213,**K,time="dawn",props=[P("note",-0.5,1.61,0.4,interior=True)],actors=[{"id":"me","pos":[0,1.7],"rot":180,"face":"surprised","anim":"lean"}],
     cam={"pos":[-1.4,2.3,-2.4],"to":[-1.2,2.2,-2.1],"look":[-0.3,1.5,0.8],"fov":55})
# 220 "Don't waste your last word on me."
shot(220,**K,time="dawn",actors=[{"id":"mom","pos":[0,-1.2],"rot":0,"faceAt":[[0,"worried"],[1.2,"happy"]],"anim":"idle"}],cam={"on":"mom","shot":"close","angle":10,"push":1})
DARK={"home":"off","bell":"off","n4":"off","n5":"off","s2":"off","s4":"off","bakery":"off"}
# 227 I walked outside,
shot(227,time="dawn",lanterns=DARK,actors=[{"id":"me","pos":[-1.2,-5.4],"walkTo":[-0.4,-2.0],"rot":10,"face":"worried","anim":"idle"}],
     cam={"pos":[0.4,1.5,2.0],"to":[0.3,1.5,1.6],"look":[-0.6,1.1,-3.2],"fov":55})
# 230 and the whole street went quiet.
shot(230,time="dawn",lanterns=DARK,crowd={"n":16,"center":[0,3.2],"spread":[8,2.0],"faces":["surprised","worried","neutral"],"anims":["idle","idle","cross"],"look":[0,-1.6]},
     actors=[{"id":"me","pos":[-1.4,-1.8],"rot":160,"face":"worried","anim":"idle"}],
     cam={"pos":[0.4,2.6,-4.4],"to":[0.4,2.4,-3.8],"look":[0,1.2,2.8],"fov":60})
# 236 I opened my mouth.
shot(236,time="dawn",lanterns=DARK,actors=[{"id":"me","pos":[0,-1.6],"rot":0,"faceAt":[[0,"worried"],[0.5,"surprised"]],"anim":"idle"}],cam={"on":"me","shot":"extreme","angle":0,"push":1,"shake":0.4})
# 240 And every dark lantern on the street
shot(240,time="dawn",lanterns=DARK,cam={"pos":[-12,3.0,3.5],"to":[-9,3.2,3.5],"look":[2,2.4,-7],"fov":62})
# 247 flickered back on.
shot(247,time="dawn",lanterns={k:{"mode":"goOn","at":0.15,"stagger":0.18} for k in ["home","bell","n4","n5","s2","s4","bakery"]},
     actors=[{"id":"me","pos":[0,-1.6],"rot":0,"face":"shocked","anim":"idle"}],
     cam={"pos":[0,1.8,3.0],"to":[0,4.6,6.0],"look":[0,2.0,-5],"fov":60})
story={"title":"Only Three Words 🤐","time":"dusk","tail":1.8,"cast":cast,"world":world,"shots":S}
json.dump(story,open(sys.argv[1] if len(sys.argv)>1 else "story.json","w"),indent=1,ensure_ascii=False)
print(len(S),"shots")
