import random
WIDTH = 640
HEIGHT = 430
TITLE="ALIEN"
count=0
xp=15
mode='LEVEL 1'


alien=Actor('alien',(50,300))
fon=Actor('fon')
fireball=Actor('fireball',(WIDTH+250,300))
fireball_2=Actor('fireball',(WIDTH+50,110))
off=Actor('off',center=(WIDTH/2,HEIGHT/2))


def draw():
    global count
    global xp
    fon.draw()
    alien.draw()
    fireball.draw()
    fireball_2.draw()
    
    screen.draw.text(str(count),pos=(10,10),color='white',fontsize=25)
    screen.draw.text(str(xp),pos=(10,410),color='white',fontsize=25)
    if xp<=0:
        off.draw()
    if mode=='LEVEL WiN':
        fon.draw()
        

def update():
    global count,xp,mode
    fireball.x-=6
    if fireball.x<=0:
        fireball.x=WIDTH+50
        count+=1
    fireball_2.x-=5
    if fireball_2.x<=0:
        fireball_2.x=WIDTH+50
        count+=1
    if keyboard.right and alien.right<=WIDTH:
        alien.x+=5

    if keyboard.left and alien.left>=0:
        alien.x-=5

    if alien.colliderect(fireball):
        fireball.x=WIDTH+random.randint(50,100)
        xp-=1
    if alien.colliderect(fireball_2):
        fireball_2.x=WIDTH+random.randint(250,350)
        xp-=1
    if (alien.colliderect(fireball) or alien.colliderect(fireball_2)) and mode=="LEVEL 1":
        alien.image='alien_hurt'
    if count>=25 and mode=='LEVEL 1':
        fon.image='fon1'
        fireball.image='s'
        fireball_2.image='ss'
        alien.image='alieen'
        xp=20
        mode="LEVEL 2"
    if count>=50 and mode=='LEVEL 2':
        fon.image='fon2'
        fireball.image='sss'
        fireball_2.image='ssss'
        alien.image='galieen'   
        xp=40  
        mode="LEVEL 3"
    if count>=80 and mode=="LEVEL 3":
        fon.image='youwin'
        mode='LEVEL WiN'



def on_key_down(key):
    global xp,count,mode
    if mode=='LEVEL 1':
        alien.image='alien'
    if keyboard.up:
        alien.y=150
        animate(alien,tween='bounce_end',duration=2,y=300)
    if keyboard.RETURN and xp<=0:
        xp=15
        count=0
        alien.pos=(50,300)
        fireball.x=WIDTH+random.randint(50,200)
        fireball_2.x=WIDTH+random.randint(250,350)
        mode='LEVEL 1'
        fon.image='fon'
        fireball.image='fireball'
        fireball_2.image='fireball'
        alien.image='alien'
