class enemy:
    def __init__(self,hp,st,df,crit,exp,name):
        self.hp=hp
        self.st=st
        self.df=df
        self.crit=[]
        for i in range(0,100):
            if i<crit:
                self.crit.append(1)
            else:
                self.crit.append(0)
        self.exp=exp
        self.name=name

boar=enemy(20,6,3,3,15,'boar')
spider=enemy(10,5,1,1,10,'spider')
goblin=enemy(50,15,5,5,30,'goblin')
lizardMan=enemy(45,10,5,3,40,'lizard man')
orge=enemy(80,25,15,10,50,'orge')
skeleton=enemy(50,30,10,25,50,'skeleton')
giantOrge=enemy(120,40,45,10,130,'giant orge')
kimera=enemy(100,35,35,25,120,'kimera')
lich=enemy(80,50,40,20,150,'lich')
deathKnight=enemy(250,70,70,40,500,'death knight')
dragonLord=enemy(230,80,80,30,450,'dragon lord')
hidra=enemy(200,70,70,40,350,'hidra')