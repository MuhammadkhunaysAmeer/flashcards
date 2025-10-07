class flashcard:
    def __init_(self,word,meaning):
        self.word=word
        self.meaning = meaning
    def __str__(self):
        return self.word+'('+self.meaning+')'
flash = []
print(welcome to the flah applictaion)
while (True):
    word = input("enter the name you want to add to flashcard")
    meaning  = input("enter 0 is u want to ADD ANOTHER FLASHCARD OTHERWISE ENTER 1"
    )
    flash.append(flashcard(word, meaning))
	option = int(input("enter 0 , if you want to add another flashcard otherwise enter 1 : "))
	
	if(option):
		break
print("\nYour flashcards")
for i in flash:
	print(">", i)
    