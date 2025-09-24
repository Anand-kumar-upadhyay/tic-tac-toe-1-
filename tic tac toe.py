import os
os.system('cls')
class board():
    def __init__(self):
        
     self.store=[" "," "," "," "," "," "," "," "," "," "]
    def display(self):
        print(" %s | %s | %s" %(self.stogit remote add origin https://github.com/Anand-kumar-upadhyay/tic-tac-toe-1-.gitre[1],self.store[2],self.store[3]))
        print("------------")
        print(" %s | %s | %s" %(self.store[4],self.store[5],self.store[6]))
        print("------------")
        print(" %s | %s | %s" %(self.store[7],self.store[8],self.store[9]))


    def update_cell(self,cell_no,player):
        if self.store[cell_no]==" ":
          self.store[cell_no]=player
    def is_winner(self,player):
      if self.store[1]==player and self.store[2]==player and self.store[3]==player:
          return True 
      if self.store[4]==player and self.store[5]==player and self.store[6]==player:
           return True 
      if self.store[7]==player and self.store[8]==player and self.store[9]==player:
          return True 
      if self.store[1]==player and self.store[4]==player and self.store[7]==player:
          return True 
      if self.store[2]==player and self.store[5]==player and self.store[8]==player:
          return True 
      if self.store[3]==player and self.store[6]==player and self.store[9]==player:
          return True 
      if self.store[1]==player and self.store[5]==player and self.store[9]==player:
          return True 
      if self.store[3]==player and self.store[5]==player and self.store[7]==player:
          return True 
      
      return False
    def is_tie(self):
       used_store=0
       for cell in self.store:
         if cell !=" ":
            used_store += 1
       if used_store== 9:
          return True  
       else:
          return False  
    def reset(self):
       self.store=[" "," "," "," "," "," "," "," "," "," "]
    
board=board()
def refresh_screen():
   os.system('cls')
   board.display() 
while True:  
  refresh_screen()   
  x_choice=int(input("turn x\nplease choose 1--9. >"))
  board.update_cell(x_choice,"X")
  refresh_screen()  
  if board.is_winner("X"):
    print("\n X wins\n")
    play_again=input(" To play game again press 1\n>").upper()
    if play_again=="1":
      board.reset()
      continue
    else:
      break
   
  if board.is_tie():
    print("\n Tie game\n")
    play_again=input("To play game again press 1\n>").upper()
    if play_again=="1":
      board.reset()
      continue
    else:
      break
  o_choice=int(input("turn o\n  please choose 1--9. >"))
  board.update_cell(o_choice,"O")
  
  if board.is_winner("O"):
    print("\n O wins\n")
    play_again=input("To play game again press 1\n>").upper()
    if play_again=="1":
      board.reset()
      continue
    else:
       break
  if board.is_tie():
    print("\n Tie game\n")
    play_again=input("To play game again press 1\n>").upper()
    if play_again=="1":
      board.reset()
      continue
    else:
      break