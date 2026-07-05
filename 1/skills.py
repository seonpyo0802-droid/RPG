import PySimpleGUI as sg

class skill():
    def __init__(self,name,effect,price,mana):
        self.name=name
        self.effect=effect
        self.got=False
        self.price=price
        self.mana=mana
        
        skills.append(self)
        skills_index.append(self.name)

skills=[]
skills_index=[]

def use_skill(skills):
    skill_layout=[]
    pass_=False
    for i in skills:
        if i.got == True:
            skill_layout.append([sg.Text(f"{i.name}",font=('Mono',14)),sg.Button('use',size=(3,1),key=f"{i.name}")])
            pass_=True
    
    cover_window=[
        [sg.Text('Skills',font=('Mono',20))],
        [sg.Column(skill_layout,size=(150,50),scrollable=True,vertical_scroll_only=True)]
        ]
    
    if pass_!=True:
        return None
    
    s_window=sg.Window("Skills", cover_window)
    
    while True:
        s_event,s_value=s_window.read()
        
        if s_event:
            break
        
        if s_event == sg.WIN_CLOSED:
            break
    s_window.close()
    return s_event

def skill_shop(skills,gold,skills_index):
    shop_layout=[]
    for i in skills:
        if i.got==True:
            shop_layout.append([sg.Text(f"{i.name}",font=("Mono",14)),sg.Text("got",font=('Mono',14))])
        elif i.got==False:
            shop_layout.append([sg.Text(f"{i.name}, price:",font=('Mono',14)),sg.Text(f"{i.price}",font=('Mono',14),key=f'P{i.name}'),sg.Button('buy',size=(3,1),key=f'{i.name}')])
    final=[[sg.Column(shop_layout,scrollable=True,vertical_scroll_only=True,size=(250,130))]]
    sh_window=sg.Window('Skill Shop',final)
    
    purchase=False
    
    while True:
        sh_event,sh_value=sh_window.read()
        
        if sh_event!=None:
            price=sh_window[f'P{sh_event}'].get()
            price=int(price)
            if price<=gold:
                gold-=price
                ind=skills_index.index(sh_event)
                skills[ind].got=True
                purchase=True
                return gold
        if sh_event==sg.WIN_CLOSED:
            if purchase==False:
                return gold
            break
    sh_window.close()

def explain():
    e_layout=[]
    for i in skills:
        e_layout.append([sg.Text(f"{i.name}",font=('Mono',20))])
        e_layout.append([sg.Text(f"{i.effect}",font=('Mono',14))])
        e_layout.append([sg.Text(f"Mana usage: {i.mana}",font=('Mono',14))])
        e_layout.append([sg.Text('')])
    
    final=[[sg.Column(e_layout,scrollable=True,vertical_scroll_only=True,size=(300,500))]]
    
    e_window=sg.Window('Skill Explanation',final)
    
    while True:
        e_event,e_value=e_window.read()
        
        if e_event==sg.WINDOW_CLOSED:
            break
    e_window.close()

StrongBlow=skill('Strong Blow','Attacks with 5 more damage',10,5)
PowerBlow=skill('Power Blow', 'Attack with 8 more damage', 15,8)
ShieldBlow=skill('Shield Blow','Attack with half damage and\nget 10 less damage in the next turn',20,2)
CrudeHeal=skill('Crude Heal','Heals 10 hp',10,5)
GreatBlow=skill('Great Blow','Attacks with 10 more damage',25,10)