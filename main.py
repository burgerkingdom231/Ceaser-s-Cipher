#This program is the starter code for the Programming Caesar's Cipher Project. 
# This code is inspired by Cracking Codes with Python: An Introduction to Building and Breaking Ciphers by Al Sweigart https://www.nostarch.com/crackingcodes (BSD Licensed)

# Global variables
possibleCharacters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
initialposition = 0
shiftedposition = 0
key = 0

# Run code


def encrypt(initialmessage,key): #if user wanted to encrpyt the message
  shiftedmessage = ""
  for char in initialmessage:
    if char in possibleCharacters:
      initialposition = possibleCharacters.find(char)
      shiftedposition = (initialposition + key) % 26 #wraps around if the key is greater than the length of the possible characters
      shiftedmessage += possibleCharacters[shiftedposition]
    else:
      shiftedmessage += char

  print("Your encrypted message is: " + shiftedmessage) #prints the shifted message
  

def decrypt(initialmessage,key): #if user wanted to decrypt the message
    shiftedmessage = ""
    for char in initialmessage:
      if char in possibleCharacters:
        initialposition = possibleCharacters.find(char)
        shiftedposition = (initialposition - key) % 26 
        shiftedmessage += possibleCharacters[shiftedposition]
      else:
        shiftedmessage += char

    print("Your decrypted message is: " + shiftedmessage)


# Introduction
def start():
  print("Welcome! This program will encrypt or decrypt your secret message using the Caesar cipher. \n\nWhen creating your message, you may only choose from the following characters: " + possibleCharacters + "\n\nLet's get started!\n")

# Receive user input
  initialmessage = input("Please enter your message: ").upper()
  key = int(input("Please enter your key: "))
  mode = input("Would you like to encrypt or decrypt your message? Use 'e' for encrypt or 'd' for decrypt: ").lower()
  while mode != "e" and mode != "d":
    mode = input("Please enter a valid answer: ").lower()
  if mode.lower() == "e":
    encrypt(initialmessage,key) #calls the encrypt function
  else:
    decrypt(initialmessage,key) #calls the decrypt function
start()