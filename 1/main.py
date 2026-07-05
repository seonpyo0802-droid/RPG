import PySimpleGUI as sg
import layouts as l
import math
import random

sg.theme("DarkBrown1")

window = sg.Window('RPG', l.main_layout)
rpg_images=[["rpgBoar","rpgSpider"],["rpgGoblin","rpgLizardMan"],["rpgOrge","rpgSkeleton"],["rpgGiantOrge","rpgKimera","rpgLich"],["rpgDeathKnight","rpgDragonLord","rpgHidra"]]
monsters=[[l.en.boar,l.en.spider],[l.en.goblin,l.en.lizardMan],[l.en.orge,l.en.skeleton],[l.en.giantOrge,l.en.kimera,l.en.lich],[l.en.deathKnight,l.en.dragonLord,l.en.hidra]]
weapons=l.it.weapon_items
armors=l.it.armor_items
weapon_index=l.it.weapon_index
armor_index=l.it.armor_index

weapon_update=[[sg.Text("Weapon Inventory",font=("Mono",20))],[sg.HorizontalSeparator()]]

armor_update=[[sg.Text("Armor Inventory",font=("Mono",20))],[sg.HorizontalSeparator()]]

player_=l.s.player
hp=player_['hp']
st=player_['strength']
df=player_['defense']
int_=player_['intelligence']
gold=player_['gold']

e_hp=0
e_st=0
e_df=0
e_exp=0
e_crit=[]
e_name=''

def nextMonster(mon_level):
    global rpg_images,monsters,player_,hp,st,df,int_,gold,e_hp,e_st,e_df,e_exp,e_crit,e_name
    
    monster_index=mon_level-1
    mon_index=random.randint(0,len(monsters[monster_index])-1)
    img=f'GUI/personal projects/1/rpgImages/level{mon_level}/{rpg_images[monster_index][mon_index]}.png'
    monster=monsters[monster_index][mon_index]
    
    window['-MONSTERIMG-'].update(img)
    hp=player_['hp']
    st=player_['strength']
    df=player_['defense']
    int_=player_['intelligence']
    gold=player_['gold']
    
    e_hp=monster.hp
    e_st=monster.st
    e_df=monster.df
    e_exp=monster.exp
    e_crit=monster.crit
    e_name=monster.name
    
    window['-EHEALTH-'].update(e_hp)
    window['-ENAME-'].update(e_name)
    window['-ESTR-'].update(e_st)
    window['-EDF-'].update(e_df)
    window['-EEXP-'].update(e_exp)
    
start=False

def check_SU():
    global player_
    
    if player_['ExtraStats']<=0:
        window['-HPU-'].update(disabled=True)
        window['-STU-'].update(disabled=True)
        window['-INTU-'].update(disabled=True)
    if player_['ExtraStats']<5:
        window['-DFU-'].update(disabled=True)
    if player_['ExtraStats']>=5:
        window['-DFU-'].update(disabled=False)
    if player_['ExtraStats']>=1:
        window['-HPU-'].update(disabled=False)
        window['-STU-'].update(disabled=False)
        window['-INTU-'].update(disabled=False)

def stat_reload():
    global hp,st,df,int_,gold
    
    window['-PHEALTH-'].update(f"Health: {player_['hp']}")
    window['-PLEVEL-'].update(f"Level: {player_['level']}")
    window['-PGOLD-'].update(f"Gold: {player_['gold']}")
    window['-PSTR-'].update(f"Strength: {player_['strength']}")
    window['-PDF-'].update(f"Defense: {player_['defense']}")
    window['-PINT-'].update(f"Intelligence: {player_['intelligence']}")
    window['-EXTRASTATS-'].update(f"{player_['ExtraStats']}")
    window['-ADF-'].update(f"+ {l.a_df}")
    window['-AST-'].update(f"+ {l.a_st}")
    window['-AINT-'].update(f"+ {l.a_int}")
    window['-AHP-'].update(f"+ {l.a_hp}")
    hp=player_['hp']
    st=player_['strength']
    df=player_['defense']
    int_=player_['intelligence']
    gold=player_['gold']

while True:
    event, values = window.read()
    
    if start==False:
        nextMonster(1)
        start=True
        window['-S-'].update(visible=False)
    
    if event == sg.WIN_CLOSED:
        break
    if event=='-BATTLE-':
        
        result=l.fight(hp+l.a_hp,st+l.a_st,int_+l.a_int,df+l.a_df,e_hp,e_st,e_df,e_name,e_crit)
        
        if result[-1]==True:
            player_['CurExperience']+=e_exp
            player_['gold']+=e_exp/5
            if player_['CurExperience']>=player_['MaxExperience']:
                player_['level']+=1
                player_['CurExperience']=0
                player_['ExtraStats']+=int(math.ceil(player_['level']/10)*5)
                player_['MaxExperience']+=math.ceil(player_['level']/10)*10
                window['-PGOLD-'].update(f"Gold: {player_['gold']}")
                window['-PXPBAR-'].update(current_count=0,max=player_['MaxExperience'])
                window['-PLEVEL-'].update(f"Level: {player_['level']}")
                window['-EXTRASTATS-'].update(f"{player_['ExtraStats']}")
            else:
                window['-PGOLD-'].update(f"Gold: {player_['gold']}")
                window['-PXPBAR-'].update(current_count=player_['CurExperience'])
            
            if result[0]=='get':
                if e_name=='kimera':
                    if weapons[5].get==True:
                        armors[3].get=True
                    elif armors[3].get==True:
                        weapons[5].get=True
                    else:
                        r=random.choice([1,2])
                        if r==1:
                            weapons[5].get=True
                        elif r==2:
                            armors[3].get=True
                elif e_name=='skeleton':
                    if weapons[3].get==True:
                        armors[2].get=True
                    elif armors[2].get==True:
                        weapons[3].get=True
                    else:
                        r=random.choice([1,2])
                        if r==1:
                            weapons[3].get=True
                        elif r==2:
                            armors[2].get=True
                else:
                    if e_name in weapon_index:
                        weapons[weapon_index.index(e_name)].get=True
                    else:
                        armors[armor_index.index(e_name)].get=True
            
            if l.it.spider_armor.get==True:
                window['-EQSA-'].update(disabled=False)
            
            if l.it.boar_spear.get==True:
                window['-EQBS-'].update(disabled=False)
            
            if l.it.lizard_man_knife.get==True:
                window['-EQLK-'].update(disabled=False)
            
            if l.it.goblin_hood.get==True:
                window['-EQGH-'].update(disabled=False)
            
            if l.it.orge_club.get==True:
                window['-EQOC-'].update(disabled=False)
            
            if l.it.lich_orbe.get==True:
                window['-EQLO-'].update(disabled=False)
            
            if l.it.bone_armor.get==True:
                window['-EQBA-'].update(disabled=False)
            
            if l.it.skeleton_arrow.get==True:
                window['-EQSKA-'].update(disabled=False)
            
            if l.it.G_orge_hammer.get==True:
                window['-EQGOH-'].update(disabled=False)
            
            if l.it.kimera_armor.get==True:
                window['-EQKA-'].update(disabled=False)
            
            if l.it.kimera_poison.get==True:
                window['-EQKP-'].update(disabled=False)
            
            if l.it.DK_great_sword.get==True:
                window['-EQDKGS-'].update(disabled=False)
            
            if l.it.DL_dragon_skin.get==True:
                window['-EQDS-'].update(disabled=False)
            
            if l.it.Hidra_poison_heart.get==True:
                window['-EQHH-'].update(disabled=False)
            
            nextMonster(int(window['-MonsterLevel-'].get()))
            check_SU()
        else:
            player_['gold']-=int(e_exp/10)
            window['-PGOLD-'].update(f"Gold: {player_['gold']}")
            player_['life']-=1
            window['-LIFE-'].update(player_['life'])
            if player_['life']<=0:
                break
    
    if event=='-RUN-':
        if player_['gold']>=1:
            nextMonster(int(window['-MonsterLevel-'].get()))
            player_['gold']-=1
            stat_reload()
    
    if event=='-HPU-':
        player_['ExtraStats']-=1
        player_['hp']+=5
        check_SU()
        stat_reload()
    
    if event=='-DFU-':
        player_['ExtraStats']-=5
        player_['defense']+=2
        check_SU()
        stat_reload()
    
    if event=='-STU-':
        player_['ExtraStats']-=1
        player_['strength']+=1
        check_SU()
        
        stat_reload()
    
    if event == '-INTU-':
        player_['ExtraStats']-=1
        player_['intelligence']+=2
        check_SU()
        stat_reload()
    
    
    if event=='-EQSA-':
        l.a_df=l.it.spider_armor.effect
        l.a_hp=0
        stat_reload()
    
    if event=='-EQGH-':
        l.a_hp=l.it.goblin_hood.effect
        l.a_df=0
        stat_reload()
    
    if event=='-EQBA-':
        l.a_hp=l.it.bone_armor.effect
        l.a_df=0
        stat_reload()
    
    if event=='-EQKA-':
        l.a_df=l.it.kimera_armor.effect
        l.a_hp=0
        stat_reload
    
    if event=='-EQDS-':
        l.a_df=l.it.DL_dragon_skin.effect
        l.a_hp=0
        stat_reload()
    
    if event=='-EQBS-':
        l.a_st=l.it.boar_spear.effect
        l.a_int=0
        stat_reload()
    
    if event=='-EQLK-':
        l.a_st=l.it.lizard_man_knife.effect
        l.a_int=0
        stat_reload()
    
    if event=='-EQOC-':
        l.a_st=l.it.orge_club.effect
        l.a_int=0
        stat_reload()
    
    if event=='-EQSKA-':
        l.a_st=l.it.skeleton_arrow.effect
        l.a_int=0
        stat_reload()
    
    if event=='-EQGOH-':
        l.a_st=l.it.G_orge_hammer.effect
        l.a_int=0
        stat_reload()
    
    if event=='-EQKP-':
        l.a_int=l.it.kimera_poison.effect
        l.a_st=0
        stat_reload()
    
    if event=='-EQLO-':
        l.a_int=l.it.lich_orbe.effect
        l.a_st=0
        stat_reload()
    
    if event=='-EQDKGS-':
        l.a_st=l.it.DK_great_sword.effect
        l.a_int=0
        stat_reload()
    
    if event=='-EQHH-':
        l.a_int=l.it.Hidra_poison_heart.effect
        l.a_st=0
        stat_reload()
    
    if event=='-SHOP-':
        player_['gold']=l.sk.skill_shop(l.sk.skills,gold,l.sk.skills_index)
        stat_reload()
    
    if event=='-EXPLAIN-':
        l.sk.explain()
window.close()