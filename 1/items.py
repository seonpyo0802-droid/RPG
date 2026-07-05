class items:
    def __init__(self,name,get,effect,stat):
        self.name=name
        self.get=get
        self.effect=effect
        self.stat=stat
        if self.stat=='at' or self.stat=='int':
            weapon_items.append(self)
            weapon_index.append(("".join(self.name.split()[0:len(self.name.split())-1])).replace('-',' '))
        else:
            armor_items.append(self)
            armor_index.append("".join(self.name.split()[0:len(self.name.split())-1]).replace('-',' '))

weapon_index=[]
weapon_items=[]
armor_items=[]
armor_index=[]

boar_spear=items('boar spear',False,2,'at')
spider_armor=items('spider armor',False,1,'def')
goblin_hood=items('goblin hood',False,10,'hp')
lizard_man_knife=items('lizard-man knife',False,7,'at')
orge_club=items('orge club',False,20,'at')
bone_armor=items('bone armor',False,30,'hp')
skeleton_arrow=items('skeleton arrow',False,15,'at')
G_orge_hammer=items('giant-orge hammer',False,35,'at')
kimera_poison=items('kimera poison',False,50,'int')
kimera_armor=items('kimera armor',False,40,'def')
lich_orbe=items('lich orbe',False,100,'int')
DK_great_sword=items('death-knight great-sword',False,120,'at')
DL_dragon_skin=items('dragon-lord dragon-skin',False,100,'def')
Hidra_poison_heart=items('hidra poison-heart',False,180,'int')