''' Heka Card Cipher'''
''' by KryptoMagick (Karl Zander) '''
from random import shuffle

class HEKA:
    def __init__(self, key=None):
        if key == None:
            self.deck = list(range(52))
        else:
        	self.deck = list(key)
        
    def gen_rand_decks(self):
    	shuffle(self.deck)
    
    # Nomce should be another deck
    def add_nonce(self, nonce):
    	for x in range(52):
    		self.deck.append(self.deck.pop(nonce[x]))
    	
    def ksa(self):
         self.deck.append(self.deck.pop(0))
         self.deck.append(self.deck.pop(0))
         
         self.deck.insert(self.deck[1], self.deck.pop(0))
         
         return self.deck[self.deck[self.deck[0]]] % 26
         
    def encrypt_letter(self, letter):
        num = ord(letter) - 65
        key = self.ksa()
        num = (num + key) % 26
        return chr(num + 65)
        
    def decrypt_letter(self, letter):
        num = ord(letter) - 65
        key = self.ksa()
        num = (num - key) % 26
        return chr(num + 65)

    def encrypt(self, letters):
        ctxt = []
        for x in range(len(letters)):
            letter = self.encrypt_letter(letters[x])
            ctxt.append(letter)
        return "".join(ctxt)

    def decrypt(self, letters):
        ptxt = []
        for x in range(len(letters)):
            letter = self.decrypt_letter(letters[x])
            ptxt.append(letter)
        return "".join(ptxt)
