import mysql.connector
import os
from dotenv import load_dotenv
load_dotenv()

def connect_db():

    connection = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)


    return connection


def add_student_db( name, age, course, marks):

    connection = connect_db()

    cursor = connection.cursor()

    querry = """
INSERT INTO student (name,age,course,marks)
VALUES ( %s, %s, %s, %s)"""

    cursor.execute(querry, ( name,age,course,marks))

    connection.commit()

    cursor.close()
    connection.close()

def view_student_db():

    connection = connect_db()
    cursor = connection.cursor()
    query = "SELECT *FROM student"

    cursor.execute(query)
    students = cursor.fetchall()
    cursor.close()
    connection.close()

    student_list = []

    for student in students:
        student_list.append({
            "id": student[0],
            "name": student[1],
            "age": student[2],
            "course": student[3],
            "marks": student[4]
        })
    return student_list

def search_student_db(student_id):
    connection = connect_db()
    cursor = connection.cursor()
    query = "SELECT * FROM student WHERE id = %s"
    cursor.execute(query,(student_id,))
    student = cursor.fetchone()
    cursor.close()
    connection.close()

    return student

def remove_student_db(student_id):
    connection = connect_db()
    cursor = connection.cursor()
    query = "DELETE FROM student WHERE id =%s"
    cursor.execute(query,(student_id,))
    connection.commit()
    cursor.rowcount
    cursor.close()
    connection.close()

    if cursor.rowcount >0:
        return True
    else:
        return False
    

def update_student_db(name,age,course,marks,id):
    connection = connect_db()
    cursor = connection.cursor()
    query = """
    UPDATE STUDENT
    SET
        name = %s,
        age = %s,
        course = %s,
        marks = %s
        
    WHERE
        id = %s
        """
    
       

    cursor.execute(query,(name,age,course,marks,id))
    connection.commit()
    cursor.close()
    connection.close()
    if cursor.rowcount > 0:
        return True
    else:
        return False
