from make_cheat_sheet import *
META=dict(day=28,total=30,title="Modules",subtitle="Reuse code and review it with AI",topic="Modules and AI Code Review",part=None,slug="modules_ai_review")
def sec(n,title,code=None,visual=None,text=None):
    def f(p,y):
        y+=p.heading(y,n,title)+4
        if text: y+=note(p,y,text)+5
        if code: y+=codeout(p,y,code)+8
        if visual: visual(p,y)
    return f
def fl(boxes,h=40):
    return lambda p,y:p.flow(M,y,boxes,h=h)
def b(t,x,g=False): return (t,x,LG if g else RULE,GT if g else NAVY)
def story(p,y):
    y+=p.heading(y,0,"Why modules?")+4
    p.tag(M,y,"WITHOUT",RED);p.tag(RX,y,"WITH",GRN)
    p.code(M,y+16,LW,["# same function copied","def add_tax(a): ...  # file 1","def add_tax(a): ...  # file 2"],bad=(1,2),sz=7.3)
    p.code(RX,y+16,LW,["# written once","import billing","billing.add_tax(100)"],hl=(1,),sz=7.3)
def anatomy(p,y):
    y+=p.heading(y,1,"Anatomy of an import")+4
    g=p.geom(M,y+28,W,["from math import sqrt","print(sqrt(49))"],sz=11)
    p.callout(g,0,6,"module",110,y+4);p.callout(g,0,18,"name we take",330,y+4)
    o=p.out(M,y+28+g.h+6,LW,run("from math import sqrt\nprint(sqrt(49))")[0])
def mistakes(p,y):
    y+=p.heading(y,6,"Common mistakes")+4
    p.tag(M,y,"1  WRONG",RED);p.tag(RX,y,"2  RIGHT",GRN)
    p.code(M,y+16,LW,["import math","print(sqrt(16))"],bad=(1,));p.code(RX,y+16,LW,["import math","print(math.sqrt(16))"],hl=(1,))
    table(p,y+58,[150,245,140],["Mistake","Error","Fix"],[["import maths","No module named 'maths'","import math"],["sqrt(16)","name 'sqrt' is not defined","math.sqrt(16)"],["import add_vat","cannot import name 'add_vat'","check spelling"],["own random.py","no attribute 'randint'","rename file"]],sz=6.6)
def quick(p,y):
    y+=p.heading(y,7,"Quick patterns")+4
    for t,c in [("Whole module","import math"),("One name","from math import sqrt"),("Short name","import datetime as dt"),("Test code",'if __name__ == "__main__":')]:
        p.pill(M,y+3,t,YEL);p.code(M+100,y,300,[c]);y+=24
def name_check(p,y):
    p.branch(M+100,y,'run directly?','test lines run','test lines skipped')
SECS=[story,anatomy,
 sec(2,"Three ways to import","import math\nfrom math import ceil\nimport datetime as dt\nprint(math.floor(4.9))\nprint(ceil(4.1))\nprint(dt.date(2026, 1, 26).month)",fl([b("import","math.floor"),b("from","ceil"),b("as","dt",True)])),
 sec(3,"Standard library","from datetime import date\nd = date(2026, 12, 31) - date(2026, 12, 1)\nprint(d.days)",fl([b("MATH","numbers"),b("RANDOM","chance"),b("DATETIME","dates"),b("JSON / CSV","data files")]),"Modules that come with Python."),
 sec(4,"Your own module and __name__",'print(__name__)\nif __name__ == "__main__":\n    print("Run directly")',name_check,"Save functions in billing.py, then write import billing."),
 sec(5,"AI code review",visual=fl([b("1. RUN","your code"),b("2. ASK","say the goal"),b("3. CHECK","each idea"),b("4. TEST","run again",True)]),text="No passwords, keys or personal data. AI can be wrong."),
 mistakes,quick]

def own(p,y):
    import subprocess,sys,tempfile,os
    code='print(__name__)\nif __name__ == "__main__":\n    print("Run directly")'
    f=os.path.join(tempfile.mkdtemp(),"main.py");open(f,"w").write(code)
    res=subprocess.run([sys.executable,f],capture_output=True,text=True).stdout.split()
    lines=[res[0],"Run directly"]; assert res==["__main__","Run","directly"]
    y+=p.heading(y,4,"Your own module and __name__")+4
    y+=note(p,y,"Save functions in billing.py, then write import billing.")+5
    y+=max(p.code(M,y,LW,SL(code),sz=7.3),p.out(RX,y,LW,lines))+8
    name_check(p,y)
SECS[4]=own
