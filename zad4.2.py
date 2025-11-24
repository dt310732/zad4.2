class Character:

    def __init__(self,hp,name,type,pos):
        self.hp = hp
        self.name = name
        self.type = type
        self.pos = pos


    def show_character(self):
        v = [hp, name, type, pos] = self.hp, self.name, self.type, self.pos

        for elem in v:
            print(elem)

char1 = Character(100,"Warrior","Enemy",[1,1])
char1.show_character()