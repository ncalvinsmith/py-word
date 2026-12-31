class Letter:    
    def __init__(self, index=None, chara=None, check=None):
        self.index = index
        self.chara = chara
        self.check = check
    def __repr__(self):
        return f"Letter(index={self.index}, chara={self.chara}, symbol={self.check})"
