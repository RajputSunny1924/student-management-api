from database import(
    add_student_db,
    view_student_db,
    search_student_db,
    remove_student_db,
    update_student_db
)

def add_student():
    while True:
        try:
            student_id = int(input("enter id: "))
        
            name = input("enter name: ")
            age = int(input("enter age: "))
            course = input("enter course: ")
            marks = int(input("enter marks: "))
        except ValueError:
            print("enter numbers only!")
            continue
            
        try:
            add_student_db(student_id, name, age, course, marks)
            print("student added suuesfuly")
            break
        except Exception as e:
            print("id already exist try diffrent id try another!: ",e)
           
    
def view_student():
    students = view_student_db()
    if students:
        for student in students:
            print(student)
    else:
        print("student not found")
    
def search_student():
    while True:
        try:
            student_id = int(input("enter student id to search: "))
        except ValueError:
            print("numbers only! ",)
            continue
        student = search_student_db(student_id)
        if student:
            print(student)
            print("student found")
            break
        else:
            print("student not found")
    
def remove_student():
    while True:
        try:
            student_id = int(input("enter student id to remove: "))
        except Exception as e:
            print("numbers only! ",e)
            continue

        student = remove_student_db(student_id)
        if student:
            print(student)
            print("student removed")
            break
        else: 
            print("student  not found")
     
 
def update_student():
    while True:
        try:
            id = int(input("enter student id to update: "))
            name = input("enter name: ")
            age = int(input("enter age: "))
            course = input("enter course: ")
            marks = int(input("enter marks: "))

        except ValueError:
            print("enter valid value")
            continue
        update = update_student_db(name,age,course,marks,id)
        if update:
            print("student updated")
            break
        else:
            print("student not found")


