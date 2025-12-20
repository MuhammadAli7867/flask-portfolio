def even_odd():
    number = int(input("Enter Number: "))
    if number % 2==0:
        print("Even")
    else:
        print("odd")
    
def grade_check():
    marks = int(input("Enter Markks: "))
    if marks >= 90:
        print("A+")
    elif marks >= 80:
        print("A")
    elif marks >= 70:
        print("B")
    elif marks >= 60:
        print("C")
    else:
        print("Fail")

while True:

      print("\n----Even-Odd & Grade Calculator----")
      print("1.Even Odd")
      print("2.Grade Calculator")
      print("3.Exit")

      try:
          choice = int(input("Enter Option (1-3): "))
      except ValueError:
          print("Invalid Option")
          continue
      
      if choice ==1:
          even_odd()
      elif choice ==2:
          grade_check()
      elif choice ==3:
          print("Program Closed")
          break
      else:
          print("invalid choice")