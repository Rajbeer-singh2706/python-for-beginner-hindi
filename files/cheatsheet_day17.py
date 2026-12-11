from make_cheat_sheet import *
META=dict(day=17,title="Functions",subtitle="Write once, run many times",topic="Functions",part=1,slug="functions")

def s0(p,y):
    p.heading(y,0,"Why use a function?")
    a=['print("Hello, Asha")','print("Welcome!")','print("Hello, Ravi")','print("Welcome!")']
    b=['def greet(name):','    print(f"Hello, {name}")','    print("Welcome!")','greet("Asha")','greet("Ravi")']
    p.pill(M,y+30,"WITHOUT",RED); p.pill(RX,y+30,"WITH A FUNCTION",GRN)
    h=max(p.code(M,y+47,LW,a,bad=(1,3)),p.code(RX,y+47,LW,b,hl=(0,)))
    yy=y+47+h+8
    p.bullet(M,yy,RED,"The same lines are written again.",LW); p.bullet(RX,yy,GRN,"Written once, used many times.",LW)

def s1(p,y):
    p.heading(y,1,"Define, then call")
    c=['def ring_bell():','    print("Ring!")','','ring_bell()','ring_bell()']
    h=p.code(M,y+34,LW,c,hl=(0,)); p.out(M,y+34+h+6,LW,run("\n".join(c))[0])
    p.bullet(RX,y+36,YEL,"def creates the function.",LW)
    p.bullet(RX,y+52,SLATE,"The body is indented.",LW)
    p.bullet(RX,y+68,SLATE,"Brackets () run it.",LW)
    x=RX
    for i,t in enumerate(["call","run body","go back"]):
        p.rect(x,y+90,74,24,YEL,r=5); p.text(x+37,y+105,t,"SB",8,NAVY,"c")
        if i<2: p.arrow(x+76,y+102,x+91,y+102)
        x+=93

def s2(p,y):
    p.heading(y,2,"Parameter and argument")
    c=['def greet(name):','    print(f"Hello, {name}")','','greet("Meera")']
    h=p.code(M,y+34,LW,c,hl=(0,)); p.out(M,y+34+h+6,LW,run("\n".join(c))[0])
    p.chip(RX,y+40,'"Meera"',"y"); p.arrow(RX+60,y+47,RX+105,y+47); p.chip(RX+110,y+40,"name","g")
    p.para(RX,y+64,LW,"Argument: the real value in the call. Parameter: the name in the def line.")

def s3(p,y):
    p.heading(y,3,"Position and keyword")
    c=['def show(name, city):','    print(name, "-", city)','','show("Imran", "Pune")','show(city="Delhi", name="Sara")']
    h=p.code(M,y+34,W,c,hl=(4,)); o=run("\n".join(c))[0]
    p.out(M,y+34+h+6,LW,o)
    p.bullet(RX,y+34+h+10,YEL,"Positional: order matters.",LW); p.bullet(RX,y+34+h+26,GRN,"Keyword: names match, any order.",LW)

def s4(p,y):
    p.heading(y,4,"return sends a value back")
    c=['def add_bills(water, power):','    return water + power','','total = add_bills(600, 900)','print(total + 100)']
    h=p.code(M,y+34,LW,c,hl=(1,)); o,ns=run("\n".join(c)); p.out(M,y+34+h+6,LW,o)
    p.chip(RX,y+40,"600","d"); p.chip(RX+34,y+40,"900","d"); p.arrow(RX+72,y+47,RX+108,y+47); p.chip(RX+112,y+40,str(ns["total"]),"n")
    p.para(RX,y+64,LW,"Store the return value in a variable. Then use it again.")

def s5(p,y):
    p.heading(y,5,"print() and return")
    c=['def a(n):','    print(n * 2)','def b(n):','    return n * 2','x = a(5)','y = b(5)','print(x, y)']
    h=p.code(M,y+34,LW,c,hl=(3,),bad=(1,)); o,ns=run("\n".join(c)); p.out(M,y+34+h+6,LW,o)
    p.table(RX,y+36,[70,192],["Name","Value it holds"],[["x",repr(ns["x"])],["y",repr(ns["y"])]])
    p.para(RX,y+90,LW,"print() only shows. return gives a value you can use. No return means None.")

def s6(p,y):
    p.heading(y,6,"return with if")
    c=['def check(marks):','    if marks >= 40:','        return "Pass"','    return "Fail"','','print(check(75))','print(check(20))']
    h=p.code(M,y+34,LW,c,hl=(2,3)); o,ns=run("\n".join(c)); p.out(M,y+34+h+6,LW,o)
    for i,(m,k) in enumerate([(75,"True"),(20,"False")]):
        yy=y+36+i*42; good=k=="True"
        p.rect(RX,yy,LW,34,LG if good else LR,GRN if good else RED,r=6)
        p.text(RX+10,yy+15,"%d >= 40 is %s"%(m,k),"MB",8.2,GT if good else RT)
        p.text(RX+10,yy+27,"returns "+ns["check"](m),"S",7.6,NAVY)
    p.para(RX,y+122,LW,"The first return that runs ends the function.")

def s7(p,y):
    p.heading(y,7,"Lists and comprehensions")
    c=['def with_delivery(price):','    return price + 30','','prices = [150, 220, 90]','print([with_delivery(x) for x in prices])']
    h=p.code(M,y+34,W,c,hl=(4,)); o,ns=run("\n".join(c))
    x=M
    for v in ns["prices"]:
        p.chip(x,y+34+h+8,str(v),"g"); p.arrow(x+30,y+34+h+15,x+52,y+34+h+15); p.chip(x+56,y+34+h+8,str(ns["with_delivery"](v)),"y"); x+=130
    p.out(M,y+34+h+30,W,o)

def mist(src):
    try: exec(src,{})
    except Exception as e: return type(e).__name__+": "+str(e)
def s8(p,y):
    p.heading(y,8,"Common mistakes")
    a=mist('say_bye()\ndef say_bye():\n    pass'); b=mist('def show_book(title, price):\n    pass\nshow_book("Atlas")')
    c=mist('def get_price():\n    pass\nget_price() + 20')
    rows=[["call before def",a,"Define it first"],["one value missing",b,"Give both values"],["print, no return",c,"Use return"],["no brackets","No error. Nothing runs.","Add ()"]]
    def cell(s,i,x,ry,w,h,v):
        if i==1:
            ls=simpleSplit(v,"M",6.8,w-8)
            for k,l in enumerate(ls[:3]): s.text(x+5,ry+9+k*8.2,l,"M",6.8,NAVY)
        else: s.text(x+5,ry+15,v,"M" if i==0 else "S",7.4,RT if i==0 else GT)
    p.table(M,y+34,[105,320,110],["Mistake","Error message","Fix"],rows,fn=cell,rh=27)

def s9(p,y):
    p.heading(y,9,"Quick patterns to remember")
    for i,(lab,c) in enumerate([("No input","def name():"),("With input","def name(a, b):"),("Give back","return a + b"),("Store it","total = name(2, 3)"),("By keyword","name(b=3, a=2)")]):
        yy=y+34+i*22
        p.pill(M,yy+3,lab,YEL,7.4); p.rect(M+90,yy,W-90,18,white,NAVY,r=4,lw=0.8); p.text(M+98,yy+12.4,c,"M",8.2)

SECS=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9]
