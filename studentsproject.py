

students = []

def add_student():
    Name= input("Enter Your Name:")
    Roll = input("Enter Your Roll No:") 
    Marks = input("Enter Your Marks:")

    student = {"name" : Name , "roll" : Roll , "marks" : Marks }
    students.append(student)
    print("students add ho gya")

    save_students()


def view_students():
    if not students:
       print("No Students Found")

    else:
       print("\n ==== STUDENTS DETAILS ====")

       for student in students:
          print(f"Roll Number: {student['roll']} , Name : {student['name']} , marks : {student['marks']} ")

def search_students():
    if not students: 
       print("Students not Found")
       return
       
    search_roll = input("Enter Your Students Roll No")
    found = False

    for student in students:
     if str(student['roll']) == search_roll:
       print("\n ===STUDENTS FOUND=== ")
       print(f"Roll no: {student['roll']} , Name : {student['name']} , marks : {student['marks']}")
       found = True
       break 

    if not found:
       print("Students Not Found With Roll Number")


def update_students():
   rollno_update = input("Enter Your Roll No for update")

   for student in students:
      if str(student['roll']) == rollno_update:
         new_marks = input("Enter Your New Marks")
         student['marks'] = new_marks
         print("Students New Marks Updates Successfully")
         return

      save_students()

   print("Students Not Found")

def delete_students():

   roll_no = input("Enter Your roll no For Remove Students data")

   for student in students:
      if str(student['roll']) == roll_no:
         students.remove(student)

         print("Students Data Delete Successfully ")
         return

      save_students()

   print("Student Not Found")

def MAIN_MENU():
   while True:
      print("1.ADD STUDENTS")
      print("2.VIEW STUDENTS")
      print("3.SEARCH STUDENTS")
      print("4.UPDATE STUDENTS")
      print("5.DELETE STUDENTS")
      print("6.EXIT")

      choice = input("Enter Your Choice")

      if choice == "1":
         add_student()
      elif choice == "2":
         view_students()
      elif choice == "3":
         search_students()
      elif choice == "4":
         update_students()
      elif choice == "5":
         delete_students()
      elif choice == "6":
         print("You Exit the Program BYYY")
         break

def save_students():
   with open("students.txt" , "w") as f:

      for student in students:
         line1 = f" {student['name']} , {student['roll']} , {student['marks']}\n"
         f.write(line1)

   print("Successfully data save in students.txt")

import os

def load_students():
 if os.path.exists("students.txt"):
  with open("students.txt", "r") as file:
     for line in file:
        data = [value.strip() for value in line.strip().split(",")]
        if len(data)  == 3:
           student = {"name":data[0],"roll":data[1],"marks":data[2]}
           students.append(student)

load_students()
MAIN_MENU()