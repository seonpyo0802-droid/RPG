import PySimpleGUI as sg
import stats as s
import enemies as en
import items as it
import random
import skills as sk

a_st=0
a_df=0
a_int=0
a_hp=0

armor_inventory_layout=sg.Column([
        [sg.Text("Armor Inventory",font=("Mono",20))],
        [sg.HorizontalSeparator()],
        [sg.Text('Spider Armor',font=('Mono',15),key='-SA-'),sg.Button('equip',size=(4,1),disabled=True,key='-EQSA-')],
        [sg.Text('Goblin Hood',font=('Mono',15),key='-GH-'),sg.Button('equip',size=(4,1),disabled=True,key='-EQGH-')],
        [sg.Text('Bone Armor',font=('Mono',15),key='-BA-'),sg.Button('equip',size=(4,1),disabled=True,key='-EQBA-')],
        [sg.Text('Kimera Armor',font=('Mono',15),key='-KA-'),sg.Button('equip',size=(4,1),disabled=True,key='-EQKA-')],
        [sg.Text('Dragon Lord Skin',font=('Mono',15),key='-DS'),sg.Button('equip',size=(4,1),disabled=True,key='-EQDS-')]
    ],scrollable=True,size=(250,300),vertical_scroll_only=True,key='-AIL-')

weapon_inventory_layout=sg.Column([
    [sg.Text("Weapon Inventory",font=("Mono",20))],
    [sg.HorizontalSeparator()],
    [sg.Text('Boar Spear',font=('Mono',15)),sg.Button('equip',size=(4,1),disabled=True,key='-EQBS-')],
    [sg.Text('Lizard Man Knife',font=('Mono',15)),sg.Button('equip',size=(4,1),disabled=True,key='-EQLK-')],
    [sg.Text('Orge Club',font=('Mono',15)),sg.Button('equip',size=(4,1),disabled=True,key='-EQOC-')],
    [sg.Text('Skeleton Arrow',font=('Mono',15)),sg.Button('equip',size=(4,1),disabled=True,key='-EQSKA-')],
    [sg.Text('Giant Orge Hammer',font=('Mono',15)),sg.Button('equip',size=(4,1),disabled=True,key='-EQGOH-')],
    [sg.Text('Kimera Poison',font=('Mono',15)),sg.Button('equip',size=(4,1),disabled=True,key='-EQKP-')],
    [sg.Text('Lich Orbe',font=('Mono',15)),sg.Button('equip',size=(4,1),disabled=True,key='-EQLO-')],
    [sg.Text('Death Knight G-Sword',font=('Mono',15)),sg.Button('equip',size=(4,1),disabled=True,key='-EQDKGS-')],
    [sg.Text('Hidra Poison Heart',font=('Mono',15)),sg.Button('equip',size=(4,1),disabled=True,key='-EQHH-')]
],scrollable=True,vertical_scroll_only=True,size=(250,300),key='-ARIL-')

inventory_layout=sg.Column([
    [armor_inventory_layout],
    [sg.HorizontalSeparator()],
    [weapon_inventory_layout]
])

door_path='GUI/personal projects/1/rpgImages/rpgDoor.png'

next_level_layout=sg.Column([
    [sg.Image(door_path)],
    [sg.Combo(['1','2','3','4','5'],default_value=1,size=(10,1),key='-MonsterLevel-')]
])

skill_layout=sg.Column([
    [sg.Button('Press to Start',size=(30,4),key='-S-',visible=True),sg.Push()],
    [sg.Text('Skills',font=('Mono',20)),sg.Button('Shop',size=(7,1),key='-SHOP-'),sg.Button('Explain',size=(7,1),key='-EXPLAIN-')],
    [sg.Push()]
])

stage_layout=sg.Column([
    [sg.Image('GUI/personal projects/1/rpgImages/question.png',key="-MONSTERIMG-")],
    [next_level_layout,sg.VerticalSeparator(),skill_layout]
])

stats_layout=sg.Column([
    [sg.HorizontalSeparator()],
    [sg.Push()],
    [sg.Text("Stats",font=("Mono",20),justification='center'),sg.Text('Life Left:',font=('Mono',14)),sg.Text(f"{s.player['life']}",font=('Mono',20),key='-LIFE-')],
    [sg.Push()],
    [sg.HorizontalSeparator()],
    [sg.Push()],
    [sg.Text(f"Level: {s.player['level']}",font=("Mono",18),text_color="white",key='-PLEVEL-')],
    [sg.Text(f"Health: {s.player['hp']}",font=("Mono",14),text_color='dark green',key='-PHEALTH-'),sg.Button('+',size=(1,1),key='-HPU-',disabled=True),sg.Text(f"+ {a_hp}",font=('Mono',10),key='-AHP-')],
    [sg.Text(f"Strength: {s.player['strength']}",font=("Mono",14),text_color="white",key='-PSTR-'),sg.Button('+',size=(1,1),key='-STU-',disabled=True),sg.Text(f"+ {a_st}",font=('Mono',10),key='-AST-')],
    [sg.Text(f"Defense: {s.player['defense']}",font=("Mono",14),text_color="white",key='-PDF-'),sg.Button('+',size=(1,1),key='-DFU-',disabled=True),sg.Text(f"+ {a_df}",font=('Mono',10),key='-ADF-')],
    [sg.Text(f"Intelligence: {s.player['intelligence']}",font=("Mono",14),text_color="white",key='-PINT-'),sg.Button('+',size=(1,1),key='-INTU-',disabled=True),sg.Text(f"+ {a_int}",font=('Mono',10),key='-AINT-')],
    [sg.Text(f"Gold: {s.player['gold']}",font=("Mono",14),text_color="yellow",key='-PGOLD-')],
    [sg.Text("Extra stats: ",font=('Mono',14)),sg.Text(f"{s.player['ExtraStats']}",key='-EXTRASTATS-')],
    [sg.Text("Experience:",font=("Mono",14),text_color="light green",key='-PEXP-'),sg.ProgressBar(s.player["MaxExperience"],orientation='h',size=(5,20),key='-PXPBAR-')],
    [sg.Push()],
    [sg.HorizontalSeparator()],
    [sg.Push()],
    [sg.Text("Enemy Stats",font=("Mono",20),justification='center')],
    [sg.Push()],
    [sg.HorizontalSeparator()],
    [sg.Push()],
    [sg.Text('Monster ---',font=('Mono',17),key='-ENAME-')],
    [sg.Text("Health:",font=("Mono",14),text_color='dark green'),sg.Text("",font=("Mono",14),text_color='dark green',key='-EHEALTH-')],
    [sg.Text("Strength:",font=("Mono",14),text_color="white"),sg.Text("",font=("Mono",14),text_color="white",key='-ESTR-')],
    [sg.Text("Defense:",font=("Mono",14),text_color="white"),sg.Text("",font=("Mono",14),text_color="white",key='-EDF-')],
    [sg.Text("Experience:",font=("Mono",14),text_color="light green"),sg.Text("",font=("Mono",14),text_color="light green",key='-EEXP-')],
    [sg.HorizontalSeparator()],
    [sg.Button('Battle',size=(10,7),key='-BATTLE-'),sg.Button('Run',size=(10,7),key='-RUN-')]
])

main_layout=[
    [inventory_layout,stage_layout,stats_layout]
]

skill_column1=sg.Column([
    [sg.Text('Strong Blow',font=('Mono',14))],
    [sg.Button('use',size=(2,1),key='-SKILLSB-')]
])

skill_column2=sg.Column([
    [sg.Text('Shield Blow',font=('Mono',14))],
    [sg.Button('use',size=(2,1),key='-SKILLSHB-')]
])

skill_column3=sg.Column([
    [sg.Text('Crude Heal',font=('Mono',14))],
    [sg.Button('use',size=(2,1),key='-SKILLCH-')]
])









def fight(hp,at,int,df,e_hp,e_at,e_df,e_name,e_crit):
    result=[]
    
    max_hp=hp
    
    result_layout=sg.Column([
        [sg.Image('GUI/personal projects/1/rpgImages/fight.png',key='-FRESULT-')]
    ])
    
    fighting=sg.Column([
        [sg.Text('hp: ',font=('Mono',14)),sg.Text(f'{hp}',font=('Mono',14),key='-FHP-'),sg.Text('at: ',font=('Mono',14)),sg.Text(f'{at}',font=('Mono',14),key='-FAT-'),sg.Text('df: ',font=('Mono',14)),sg.Text(f'{df}',font=('Mono',14),key='-FDF-'),sg.Text('int: ',font=('Mono',14)),sg.Text(f'{int}',font=('Mono',14),key='-FINT-')],
        [sg.Button('Attack!',size=(10,3),key='-ATTACK-',disabled=False),sg.Button('Skill!',size=(10,3),key='-SKILL-',disabled=False)],
        [sg.Push()],
        [sg.Text('Your Turn',font=('Mono',20),key="-TURN-"),sg.Button('Continue',size=(10,3),key='-C-',disabled=True)],
        [sg.Push()],
        [sg.Text(f'{e_name}\'s hp: ',font=('Mono',14)),sg.Text(f'{e_hp}',font=('Mono',14),key='-EFHP-'),sg.Text(f'{e_name}\'s at: ',font=('Mono',14)),sg.Text(f'{e_at}',font=('Mono',14),key='-EFAT-'),sg.Text(f'{e_name}\'s df: ',font=('Mono',14)),sg.Text(f'{e_df}',font=('Mono',14),key='-EFDF-')]
    ])
    
    fight_layout=[
        [fighting,result_layout]
    ]
    
    addition=0
    decreasement=0
    
    f_window=sg.Window('Fighting Station',fight_layout)
    
    while True:
        event,values = f_window.read()
        
        if event=='-ATTACK-':
            if e_df==0:
                e_hp-=(at+addition)
                f_window['-EFHP-'].update(f'{e_hp}')
                f_window['-TURN-'].update(f'{e_name}\'s Turn')
                f_window['-C-'].update(disabled=False)
            else:
                if at-e_df<=0:
                    pass
                else:
                    e_hp-=(at-e_df+addition)
                    f_window['-EFHP-'].update(f'{e_hp}')
                f_window['-TURN-'].update(f'{e_name}\'s Turn')
                f_window['-C-'].update(disabled=False)
            if e_hp<=0:
                ins=[]
                for j in range(100):
                    if j<10:
                        ins.append(1)
                    else:
                        ins.append(0)
                if random.choice(ins)==1:
                    result.append('get')
                f_window['-FRESULT-'].update('GUI/personal projects/1/rpgImages/win.png')
                break
            f_window['-ATTACK-'].update(disabled=True)
            f_window['-SKILL-'].update(disabled=True)
            addition=0
        if event=='-C-':
            critical=0
            if random.choice(e_crit)==1:
                critical=e_at*random.randint(1,4)
            if df==0:
                if (e_at+critical-decreasement)>0:
                    hp-=(e_at+critical-decreasement)
                else:
                    pass
                f_window['-FHP-'].update(f'{hp}')
                f_window['-TURN-'].update('Your Turn')
                f_window['-C-'].update(disabled=True)
            else:
                if e_at-df<=0:
                    pass
                else:
                    hp-=(e_at-df+critical)
                    f_window['-FHP-'].update(f'{hp}')
                f_window['-TURN-'].update('Your Turn')
                f_window['-C-'].update(disabled=True)
            if hp<=0:
                f_window['-FRESULT-'].update('GUI/personal projects/1/rpgImages/lose.png')
                sg.WIN_CLOSED
                break
            f_window['-ATTACK-'].update(disabled=False)
            f_window['-SKILL-'].update(disabled=False)
            decreasement=0
        
        if event=='-SKILL-':
            which_skill=sk.use_skill(sk.skills)
            if which_skill==False:
                pass
            elif which_skill=='Strong Blow':
                if int-sk.StrongBlow.mana>=0:
                    int-=sk.StrongBlow.mana
                    f_window['-FINT-'].update(int)
                    if e_df==0:
                        e_hp-=(at+5)
                        f_window['-EFHP-'].update(f'{e_hp}')
                        f_window['-TURN-'].update(f'{e_name}\'s Turn')
                        f_window['-C-'].update(disabled=False)
                    else:
                        if at-e_df<=0:
                            pass
                        else:
                            e_hp-=(at-e_df+5)
                            f_window['-EFHP-'].update(f'{e_hp}')
                        f_window['-TURN-'].update(f'{e_name}\'s Turn')
                        f_window['-C-'].update(disabled=False)
                    if e_hp<=0:
                        
                        ins=[]
                        for j in range(100):
                            if j<10:
                                ins.append(1)
                            else:
                                ins.append(0)
                        if random.choice(ins)==1:
                            result.append('got')
                        f_window['-FRESULT-'].update('GUI/personal projects/1/rpgImages/win.png')
                        sg.WIN_CLOSED
                        break
                    f_window['-ATTACK-'].update(disabled=True)
                    f_window['-SKILL-'].update(disabled=True)
                else:
                    pass
            elif which_skill=='Power Blow':
                if int-sk.PowerBlow.mana>=0:
                    int-=sk.PowerBlow.mana
                    f_window['-FINT-'].update(int)
                    if e_df==0:
                        e_hp-=(at+8)
                        f_window['-EFHP-'].update(f'{e_hp}')
                        f_window['-TURN-'].update(f'{e_name}\'s Turn')
                        f_window['-C-'].update(disabled=False)
                    else:
                        if at-e_df<=0:
                            pass
                        else:
                            e_hp-=(at-e_df+5)
                            f_window['-EFHP-'].update(f'{e_hp}')
                        f_window['-TURN-'].update(f'{e_name}\'s Turn')
                        f_window['-C-'].update(disabled=False)
                    if e_hp<=0:
                        
                        ins=[]
                        for j in range(100):
                            if j<10:
                                ins.append(1)
                            else:
                                ins.append(0)
                        if random.choice(ins)==1:
                            result.append('got')
                        f_window['-FRESULT-'].update('GUI/personal projects/1/rpgImages/win.png')
                        sg.WIN_CLOSED
                        break
                    f_window['-ATTACK-'].update(disabled=True)
                    f_window['-SKILL-'].update(disabled=True)
                else:
                    pass
            elif which_skill=='Shield Blow':
                if int-sk.ShieldBlow.mana>=0:
                    int-=sk.ShieldBlow.mana
                    f_window['-FINT-'].update(int)
                    decreasement+=10
                    if e_df==0:
                        e_hp-=(at/2)
                        f_window['-EFHP-'].update(f'{e_hp}')
                        f_window['-TURN-'].update(f'{e_name}\'s Turn')
                        f_window['-C-'].update(disabled=False)
                    else:
                        if at-e_df<=0:
                            pass
                        else:
                            if (at/2-e_df)>0:
                                e_hp-=(at/2-e_df)
                            else:
                                pass
                            f_window['-EFHP-'].update(f'{e_hp}')
                        f_window['-TURN-'].update(f'{e_name}\'s Turn')
                        f_window['-C-'].update(disabled=False)
                    if e_hp<=0:
                        
                        ins=[]
                        for j in range(100):
                            if j<10:
                                ins.append(1)
                            else:
                                ins.append(0)
                        if random.choice(ins)==1:
                            result.append('got')
                        f_window['-FRESULT-'].update('GUI/personal projects/1/rpgImages/win.png')
                        sg.WIN_CLOSED
                        break
                    f_window['-ATTACK-'].update(disabled=True)
                    f_window['-SKILL-'].update(disabled=True)
                else:
                    pass
            elif which_skill=='Crude Heal':
                if int-sk.CrudeHeal.mana>=0:
                    int-=sk.CrudeHeal.mana
                    f_window['-FINT-'].update(int)
                    hp+=10
                    if hp>max_hp:
                        hp=max_hp
                    f_window['-FHP-'].update(hp)
                    f_window['-TURN-'].update(f'{e_name}\'s Turn')
                    f_window['-C-'].update(disabled=False)
                    f_window['-ATTACK-'].update(disabled=True)
                    f_window['-SKILL-'].update(disabled=True)
                else:
                    pass
            elif which_skill=='Great Blow':
                if int-sk.GreatBlow.mana>=0:
                    int-=sk.GreatBlow.mana
                    f_window['-FINT-'].update(int)
                    if e_df==0:
                        e_hp-=(at+10)
                        f_window['-EFHP-'].update(f'{e_hp}')
                        f_window['-TURN-'].update(f'{e_name}\'s Turn')
                        f_window['-C-'].update(disabled=False)
                    else:
                        if at-e_df<=0:
                            pass
                        else:
                            e_hp-=(at-e_df+10)
                            f_window['-EFHP-'].update(f'{e_hp}')
                        f_window['-TURN-'].update(f'{e_name}\'s Turn')
                        f_window['-C-'].update(disabled=False)
                    if e_hp<=0:
                        
                        ins=[]
                        for j in range(100):
                            if j<10:
                                ins.append(1)
                            else:
                                ins.append(0)
                        if random.choice(ins)==1:
                            result.append('get')
                        f_window['-FRESULT-'].update('GUI/personal projects/1/rpgImages/win.png')
                        sg.WIN_CLOSED
                        break
                    f_window['-ATTACK-'].update(disabled=True)
                    f_window['-SKILL-'].update(disabled=True)
                else:
                    pass
    
    f_window.close()
    
    if e_hp<=0:
        result.append(True)
        return result
    else:
        result.append(False)
        return result