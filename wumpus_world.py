import random
from numpy import *
from IPython.display import clear_output
import time
######################################################
## we create cell class to make 6*6 rooms and put rules of the game-->(KBAgent)
class Cell:
    # we called our agent("minion")-wumpus=deadwumpus-stench-pit-breeze-gold..
    def __init__(self,xpos=0,ypos=0):
        self.minion=False
        self.wumpus=False
        self.deadWumpus=False
        self.stench=False
        self.pit=False
        self.breeze=False
        self.gold=False
        self.scream=False
        self.start=False
        self.wall=False
        self.empty=True
        self.visited=False
        self.xpos=xpos
        self.ypos=ypos
  #overriding of objects
    def __str__(self):
        S=""
        if self.wumpus==True:
            S+="🧟"
        if self.stench==True:
            S+="s"
        if self.pit==True:
            S+="p"
        if self.breeze==True:
            S+="b"
        if self.gold==True:
            S+="G"
        if self.wall==True:
            S+="I"
        if self.empty==True:
            S+="O"
        if self.minion==True:
            S+="🥷"
        S=("{0:4}".format(S))   
        return S                
################################    
    # create scary world class to put our world
class ScaryWorld:
    def __init__(self,width=4,height=4):
        self.height=height+2
        self.width=width+2
        self.startY=1
        self.startX=1
        self.resetWorld()
        self.solvable=False
        #create an empty world
    def makeWorld(self):
        for h in range(self.height):
            self.world.append([])
            for w in range(self.width):
                self.world[h].append([])   
        for h in range(len(self.world)):
            for w in range(len(self.world[h])):
                cell=Cell(h,w)
                if(h==0 or h==self.height-1 or w==0 or w==self.width-1):
                    cell.wall=True
                    cell.empty=False
                self.world[h][w]=cell    
## reset world
    def resetWorld(self):
     self.world=[]
     self.makeWorld()
## put pitss and gold...
    def putThings(self): 
        x=0
        xm=[0,1,0,-1]
        ym=[-1,0,1,0]
        next="p"
        checkPos=False
        while checkPos==False:
            tx=random.randint(self.startX,self.width-1)
            ty=random.randint(self.startY,self.height-1)
            if tx!=self.startX and ty!=self.startY:
                if next=="p":
                    if self.world[ty][tx].wall==False and self.world[ty][tx].pit==False:
                        self.world[ty][tx].pit=True
                        self.world[ty][tx].empty=False
                        for i in range(4):
                            if self.world[ty+ym[i]][tx+xm[i]].wall==False and self.world[ty+ym[i]][tx+xm[i]].pit==False:
                                self.world[ty+ym[i]][tx+xm[i]].breeze=True
                                self.world[ty+ym[i]][tx+xm[i]].empty=False
                        x+=1
                        if x==3:
                            next="W"
                elif next=="W":
                    if self.world[ty][tx].wall==False and self.world[ty][tx].pit==False:
                        self.world[ty][tx].wumpus=True
                        self.world[ty][tx].empty=False
                        for i in range(4):
                            if self.world[ty+ym[i]][tx+xm[i]].wall==False and self.world[ty][tx].pit==False:
                                self.world[ty+ym[i]][tx+xm[i]].stench=True
                                self.world[ty+ym[i]][tx+xm[i]].empty=False
                        next="G"
                elif next=="G":
                    if self.world[ty][tx].wall==False and self.world[ty][tx].wumpus==False and self.world[ty][tx].pit==False:
                        self.world[ty][tx].gold=True
                        self.world[ty][tx].empty=False
                        checkPos=True

### perform bfs 3lshan n4of  if the world is solvable or not
    def findGold(self):
       xm=[0,1,0,-1]
       ym=[-1,0,1,0]
       front=[]
       front.append(self.world[1][1])
       gold=False
       while len(front)>0 or gold==True:
           newFront=[]
           for cell in front:
               self.world[cell.ypos][cell.xpos].visited=True
               if self.world[cell.ypos][cell.xpos].gold==True:
                   gold=True
                   return gold
               for i in range(4):
                   if self.world[cell.ypos+ym[i]][cell.xpos+xm[i]].pit==False and self.world[cell.ypos+ym[i]][cell.xpos+xm[i]].wumpus==False and self.world[cell.ypos+ym[i]][cell.xpos+xm[i]].visited==False and self.world[cell.ypos+ym[i]][cell.xpos+xm[i]].wall==False:
                         newFront.append(self.world[cell.ypos+ym[i]][cell.xpos+xm[i]])
           front=newFront
       self.solvable=gold
       return gold

 # silence the echoSystem of the wumpus scream in the world
    def  silenceEchoSystem(self):
        for y in range(len(self.world)):
            for x in range (len(self.world[y])):
                self.world[y][x].scream=False   
 ############################################################
                ####   Minion == agnet  ####
 ###########################################################
 # create class for agnet /minion
class Minion:
    def __init__(self,world) :
         self.mapHeight=world.height
         self.mapWidth=world.width
         self.resetMinion()


## reset agent/minion
    def resetMinion(self):
        self.alive=True
        self.gold=False
        self.points=0
        self.direction="RIGHT"
        self.arrow=1 
        self.route=[]
        self.xpos=1
        self.ypos=1
        self.makeMap()
#make an empty map of the world in the "-->mind<--" of the agent/minion
    def makeMap(self):
        self.map=[]
        for h in range(self.mapHeight):
            self.map.append([])
            for w in range(self.mapWidth):
                cell=Cell()
                if(h==0 or h==self.mapHeight-1 or w==0 or w==self.mapWidth-1):
                    cell.wall=True
                    cell.empty=False
                if h==self.ypos and w==self.xpos:
                    cell.minion=True
                    cell.empty=False
                self.map[h].append(cell)
## move the minion in the world based on the action input  sent with the call
    def moveMinion(self, world, action):
        if action[0:4]=="LOOK":
            if action=="LOOK UP":
                self.direction="UP"
            elif action=="LOOK RIGHT":
                self.direction="RIGHT"
            elif action=="LOOK DOWN":
                self.direction="DOWN"
            elif action=="LOOK LEFT":
                self.direction="LEFT"
        else:
            self.points-=1
            self.map[self.ypos][self.xpos].minion=False
            self.map[self.ypos][self.xpos].empty=True
            xm=[0,1,0,-1]
            ym=[-1,0,1,0]
            if action=="UP":
                 direction=0
                 self.direction="UP"
            elif action=="RIGHT":
                direction=1
                self.direction="RIGHT"
            elif action=="DOWN":
                direction=2
                self.direction="DOWN"
            elif action=="LEFT":
                direction=3
                self.direction="LEFT"
            Cell=world.world[self.ypos+ym[direction]][self.xpos+xm[direction]]
            self.percepts(Cell)
            if Cell.wall==False:
                if self.map[self.ypos][self.xpos].stench==True or self.map[self.ypos][self.xpos].breeze==True:
                    self.map[self.ypos][self.xpos].empty=False
                self.ypos=self.ypos+ym[direction]
                self.xpos=self.xpos+xm[direction]
            self.map[self.ypos][self.xpos].minion=True
            self.map[self.ypos][self.xpos].empty=False
## what the agent/minion can percieve when entering a room
    def percepts(self, cell):
        if cell.wumpus:
            self.map[cell.ypos][cell.xpos].wumpus=True
            clear_output()
            print("heeeeelp meeee!")
            time.sleep(2)
            self.alive=False
            self.points-=1000
        elif cell.pit:
            self.map[cell.ypos][cell.xpos].pit=True
            clear_output()
            print("aaaaaaaaaaaah!")
            time.sleep(2)
            self.alive=False
            self.points-=1000
        elif cell.gold:
            self.map[cell.ypos][cell.xpos].gold=True
            self.gold=True        
            self.points+=1000
        else:
            if cell.scream:
                self.map[cell.ypos][cell.xpos].scream=True
            if cell.stench:
                self.map[cell.ypos][cell.xpos].stench=True
            if cell.breeze:
                self.map[cell.ypos][cell.xpos].breeze=True
            if cell.wall:
                self.map[cell.ypos][cell.xpos].wall=True
                clear_output()
                print("BUMB!")
                time.sleep(2)
 ## shoot an arrow 
    def shootArrow(self,world):
        if self.arrow>0:
            self.points-=10
            self.arrow-=1
            direction=1
            hit=False
            xm=[0,1,0,-1]
            ym=[-1,0,1,0]
            if self.direction=="UP":
                direction=0
            elif self.direction=="RIGHT":
                direction=1
            elif self.direction=="DOWN":
                direction=2
            elif self.direction=="LEFT":
                direction=3
            y=0
            x=0
            while hit==False:
                if world.world[self.ypos+ym[direction]+y][self.xpos+xm[direction]+x].wumpus==True:
                    hit=True
                    world.world[self.ypos+ym[direction]+y][self.xpos+xm[direction]+x].scream=True         
                    world.world[self.ypos+ym[direction]+y][self.xpos+xm[direction]+x].wumpus=False
                    world.world[self.ypos+ym[direction]+y][self.xpos+xm[direction]+x].deadWumpus=True  
                    if world.world[self.ypos+ym[direction]+y][self.xpos+xm[direction]+x].breeze==False:
                        world.world[self.ypos+ym[direction]+y][self.xpos+xm[direction]+x].empty=True                                                                                                                      
                    clear_output()
                    print("Screaaam ! WUMPUS DEAD ☠️!")
                    for y in range(len(world.world)):
                        for x in range (len(world.world[y])):
                            world.world[y][x].scream=True
                    time.sleep(3)
                elif world.world[self.ypos+ym[direction]+y][self.xpos+xm[direction]+x].wall==True:
                    hit=True
                    clear_output()
                    print("BUNB...echoes across the cave ..probable hit a wall..or..? ")            
                    time.sleep(3)
                else:
                    if direction==0:
                        y-=1
                    elif direction==1:
                        x+=1
                    elif direction==2:
                        y+=1
                    elif direction==3:
                        x-=1
        else:
            clear_output()
            print("minion has no arrows left.. the wumpus will finish him 💀")
            time.sleep(3)

##overridng the to string function of the object
    def __str__(self):
        S=""
        if self.map.wumpus==True:
            S+="W"
        if self.map.stench==True:
            S+="s"
        if self.map.pit==True:
            S+="p"
        if self.map.breeze==True:
            S+="b"
        if self.map.gold==True:
            S+="G"
        if self.map.wall==True:
            S+="I"
            self.map.empty=False
        if self.map.empty==True:
            S+="O"
        if self.map.visited:
            if self.gold==True:
                S="GOLD"
            else:
                if self.minion==False:
                    S="V"
        if self.map.minion==True:
            S+="@"
        S=("{0:4}".format(S))
        return S    

#######################
#**** MAIN class *****#
######################
# Welcome player
print("\n\n")   
welcome="Welcome to Wumpus World Game🎮"
for char in welcome:
    print(char, end=" ")
    time.sleep(0.1)
time.sleep(2)
clear_output()

#create the world with putting things
world=ScaryWorld(4,4)
world.putThings()

solvable=False
reset=True
exit=False
play=True
echo=0

while not exit:
    #reset world and minion
    if reset:
        solvable=False
        while not solvable:
            world.resetWorld()
            world.putThings()
            solvable=world.findGold()
        minion=Minion(world)
        reset=False
        play=True
    #play the game
    if play:
        exit=False
        askTry=False
        while minion.alive==True and minion.gold==False  and play:
            if world.world[minion.ypos][minion.xpos].scream==True:
                echo+=1
                if echo==3:
                    echo=0
                    world.silenceEcho()
            clear_output()

            ##printing the world that we can see it 
            #flush like an garbage collector in python
            print("Scary world we can see it!🎮\n") 
            for i in range(len(world.world)):
                for j in range(len(world.world[i])):
                    print(world.world[i][j], end=" ",flush=True)
                print("\n")  

            #printing the minion map with what its known
            print("\n Minion map:\n")   
            for i in range(len(minion.map)):
                for j in range(len(minion.map[i])):
                    print(minion.map[i][j], end=" ",flush=True)
                print("\n") 


                ##print minion info
                print("Minion facing: ",minion.direction)
                print("Minion points: ",minion.points)
                print("your minion senses: ")
                if minion.map[minion.ypos][minion.xpos].stench==True or minion.map[minion.ypos][minion.xpos].breeze==True or  minion.map[minion.ypos][minion.xpos].pit==True:
                    if world.world[minion.ypos][minion.xpos].scream==True:
                        print("A terrible scream echoes in the cave....")
                    if minion.map[minion.ypos][minion.xpos].stench==True:
                        print(" stench")
                    if minion.map[minion.ypos][minion.xpos].breeze==True:
                        print("there is a breeze") 
                    if world.world[minion.ypos][minion.xpos].deadWumpus==True:
                        print("\n the wumpus kill minion")    
                    print("")
                else:
                    print("no thing") 
                 #get the action from the player
                try :
                    print("MENU")
                    print("MOVEMENT: UP | DOWN | RIGHT | LEFT")
                    print("LOOK: LOOK UP|  LOOK RIGHT | LOOK DOWN | LOOK LEFT")
                    print("ACTIONS : SHOOT | RESET | EXIT")
                    movement=input("Enter direction: ").upper()
                    if movement=="SHOOT":
                        minion.shootArrow(world)
                    elif movement=="UP" or movement=="RIGHT"or movement=="DOWN" or movement=="LEFT":
                        minion.moveMinion(world,movement)
                    elif movement =="LOOK UP" or movement=="LOOK RIGHT" or movement=="LOOK DOWN" or movement=="LOOK LEFT" :
                        minion.moveMinion(world,movement)
                    elif movement=="EXIT":
                        play=False
                        exit=True
                    elif movement=="RESET":
                        play=False
                        reset=True  
                    else:
                        clear_output()
                        print("check your spelling")
                        time.sleep(2)
                except:
                    clear_output()
                    print("check your spelling!")
                    time.sleep(2)
           #check if the gold found when executing the game
            if minion.gold==True:
                clear_output()
                for i in range(len(minion.map)):
                    for j in range(len(minion.map[i])):
                        print(minion.map[i][j], end=" ",flush=True)
                    print("\n")   
                print("your agent won the game ")
                print("your minion ran away with ",minion.points," points ")
            else:
                clear_output()
                for i in range(len(minion.map)):
                    for j in range(len(minion.map[i])):
                        print(minion.map[i][j], end=" ",flush=True)
                    print("\n") 
                    print("your minion daed")
                    exit=True
                    if exit:
                        exit=False
                        # would you want to have another try player?
                        if not reset:
                            while not askTry:
                                try:
                                    userInput=input("try again (Y/N) ").upper()
                                    if userInput=="YES":
                                        reset=True
                                        play=False
                                    elif userInput=="NO":
                                        exit=True
                                    askTry=True
                                except:
                                    clear_output()
                                    print("check your spelling")
                                    time.sleep(2) 
                                    print("\n\n")     


