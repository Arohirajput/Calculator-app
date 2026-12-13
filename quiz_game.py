
## QUIZ GAME 🎮
print("Welcome to Quiz game!")
score = 0

a=input("1.Capital of india?")
if a.lower() == "delhi":
  print("correct🎉🎉")
  score += 1
else:
  print("Wrong try again😊!")

b=input("2.What is national bird of india ?")
if b.lower() == "peacock":
  print("Correct🎉🎉")
  score += 1
else:
  print("Wrong try agin😊!")

c=input("3.What is 2+2?")
if c == "4":
  print("Coreect🎉🎉"")
  score +=1
else:
  print("Wrong try again😊!")

print("Your final score:",score,"/3")
print("Thanks for playing keep smiling always😊")

