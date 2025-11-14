class Tree:
    #declare treename : string, heightgrowth : int, maxheight : int, maxwidth : int, evergreen : boolean
    def __init__(self,treename,heightgrowth,maxheight,maxwidth,evergreen):
        self.treename=treename
        self.heightgrowth=heightgrowth
        self.maxheight=maxheight
        self.maxwidth=maxwidth
        self.evergreen=evergreen
    def gettreename(self):
        return self.treename
    def getgrowth(self):
        return self.heightgrowth
    def getmaxheight(self):
        return self.maxheight
    def getmaxwidth(self):
        return self.maxwidth
    def getevergreen(self):
        return self.evergreen
def Readdata():
    trees = []
    try:
        f = open("Trees.txt","r")
        for line in f:
            line = line.strip().split(",")
            treedone = Tree(line[0],line[1],line[2],line[3],line[4])
            trees.append(treedone)
            # print(treedone.gettreename(),treedone.getgrowth(),treedone.getmaxheight(),treedone.getmaxwidth(),treedone.getevergreen())
            return trees
    except FileNotFoundError:
        print("file not found")

#main 
Readdata()
