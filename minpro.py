# Student Grading System
import sqlite3
conn = sqlite3.connect("US4.db")
conn.execute("PRAGMA foreign_keys = ON")
c = conn.cursor()


c.execute("""
CREATE TABLE IF NOT EXISTS teacher (
    t_id TEXT PRIMARY KEY,
    name TEXT,
    year TEXT
);
""")
c.execute("""
CREATE TABLE IF NOT EXISTS student (
    s_id TEXT PRIMARY KEY,
    name TEXT,
    year TEXT
);
""")
c.execute("""
CREATE TABLE IF NOT EXISTS login (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    password TEXT,
    user_type TEXT,
    teacher_id text,
    student_id text,
    FOREIGN KEY (teacher_id) REFERENCES teacher(t_id),
    FOREIGN KEY (student_id) REFERENCES student(s_id)
);
""")
c.execute("""
CREATE TABLE IF NOT EXISTS Marks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    roll_no TEXT,
    year INTEGER,
    maths INTEGER,
    physics INTEGER,
    chemistry INTEGER,
    biology INTEGER
   
);""")
c.execute("""
CREATE TABLE IF NOT EXISTS leave_date (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date1 real,
    date2 real,
    roll_no TEXT,
    reason text,
    status text
    
);
""")
def register_teacher():
    print("\n---Teacher Registration---\n")
    name = input("Teacher Name:")
    year = input("Class:")
    teacher_id = input("Teacher ID:")

    password1 = input("Create Password:")
    password2 = input("Confirm Password:")

    if password1 != password2:
        print("Passwords do not match!")
        return

    try:
        c.execute(
            "INSERT INTO teacher(t_id,name,year)VALUES(?,?,?)",
            (teacher_id, name, year)
        )

        c.execute(
            "INSERT INTO login (password,user_type,teacher_id)VALUES(?,?,?)",
            (password1, "teacher", teacher_id)
        )

        conn.commit()
        print("Teacher registered successfully!")

    except sqlite3.IntegrityError:
        print("Teacher ID already exists!")

def register_student():
    print("\n---Student Registration---\n")
    name = input("Student Name:")
    year = input("Class:")
    student_id = input("Student ID:")

    password1 = input("Create Password:")
    password2 = input("Confirm Password:")

    if password1 != password2:
        print("Password doesn't match!")
        return

    try:
        # Insert student
        c.execute(
            "INSERT INTO student(s_id,name,year)VALUES(?,?,?)",
            (student_id, name, year)
        )

        # Insert login
        c.execute(
            "INSERT INTO login (password,user_type,student_id)VALUES(?,?,?)",
            (password1,"student",student_id)
        )

        conn.commit()
        print("Student registered successfully!")

    except sqlite3.IntegrityError:
        print("Student ID already exists!")
def login():
    global current_user
    global c_user
    current_user = None
    print("\n---Login---\n")
    c_user = input("Enter your Id: ")
    password = input("Enter password: ")
    try:
        c.execute("SELECT user_type FROM login WHERE teacher_id=? AND password=?", (c_user,password))
        user = c.fetchone()
        if user:
            current_user = user[0]
        # print(current_user)
            print("Staff Login Successful")
            return

        c.execute("SELECT user_type FROM login WHERE student_id=? AND password=?", (c_user,password))
        user = c.fetchone()

        if user:
            current_user = user[0]
            print("Student Login Successful")
            return
        print("Invalid Login")
    except:
        print("Error.. try again")

def notify():
    print("\n---NOTIFICATION---\n")
    print("""
    Children will be invited to wear their Christmas Jumpers/t-shirts on Christmas Dinner day on Wednesday 17th December.
    This year, we will be raising money for our own Young Carers and also Macmillan charity. We currently have 22
    Young Carers at ABC School, unfortunately this is not a group of children where there is any allocated funding
    and raising money for them will fund their pantomime trip and any craft, cooking or further enrichment opportunities this year.""")

def students():
    while True:
        print("\n--- STUDENT MENU ---\n")
        print("1:Results")
        print("2:Leave request")
        print("3:Notification")
        print("4:Exit")
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input.")
            continue
        try:
            if choice==1:
                print("\n---Results---\n")
                a=c_user
                print("Maths,Physics,Chemistry,Biology")
                c.execute("""select maths,physics,chemistry,biology from Marks where roll_no=?""",(a,))
                result=c.fetchone()
                print(result)
                if result:
                    total=sum(result)
                    print("Total marks=",total)
                    average = total / len(result)
                    print("Average marks =", average)
                    if average >= 90:
                        print("Grade is A.")
                        print("Excellent work.Keep up the outstanding effort!!!")
                    elif 80 <= average < 90:
                        print("Grade is B.")
                        print("Very good performance. A little more practice will make it excellent.")
                    elif 70 <= average < 80:
                        print("Grade is C.")
                        print("Satisfactory work. With more effort, improvement is possible.")
                    elif 60 <= average < 70:
                        print("Grade is D.")
                        print("Needs more focus and practice to improve performance.")
                    else:
                        print("Grade is F.")
                        print("Significant improvement is required. Extra support is recommended.")
                else:
                  print("Marks not available")

            elif choice==2:
                while True:
                    print("\n--- Leave Request ---\n")
                    print("1: Apply leave request")
                    print("2: View requests")
                    print("3: Back to Student Menu")
                    try:
                        ch=int(input("Enter your choice: "))
                    except ValueError:
                        print("Invalid input.")
                        continue
                    if ch==1:
                        roll=c_user
                        startdate=input("Enter start date dd/mm/yy:")
                        enddate=input("Enter end date dd/mm/yy:")
                        reason=input("Enter your reason (sick/travel/other:")
                        print("If it is other please inform  your counsellor and get permission")
                        c.execute("""insert into leave_date (roll_no,date1,date2,reason,status)
                                VALUES (?,?,?,?,?);
                                """, (roll,startdate,enddate,reason,"pending"))
                        conn.commit()
                        print("Leave request done")

                    elif ch==2:
                        roll=c_user
                        c.execute("""
                                    SELECT id, date1, date2, reason, status
                                    FROM leave_date
                                    WHERE roll_no=?
                                """, (roll,))
                        request = c.fetchall()
                        if request:
                            for i in request:
                                print(i)
                            c.fetchall()

                        else:
                           print("No leave requests found.")

                    elif ch==3:
                        break
                    else:
                        print("Invalid choice")
            elif choice==3:
                notify()

            elif choice==4:
                break
            else:
                print("Invalid")
        except:
            print("Error")

def teacher():
    while True:
        print("\n--- TEACHER MENU ---\n")
        print("1: Evaluation")
        print("2: Student Leave Request")
        print("3: Notification")
        print("4: Search")
        print("5: Exit")
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input.")
            continue
        try:
            if choice == 1:
                evaluation()
            elif choice == 2:
                leave_request_teacher()
            elif choice == 3:
                notify()
            elif choice == 4:
                search()
            elif choice == 5:
                break
            else:
                print("Invalid choice")

        except:
            print("Error")

def leave_request_teacher():
    while True:

        print("\n----Student Leave Request----\n")
        print("1 = New Leave Request")
        print("2 = Rejected Leave Request")
        print("3 = Back to Main Menu")
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input.")
            continue
        try:
            if choice==1:
                c.execute("SELECT id, date1, date2, roll_no, reason FROM leave_date WHERE status='pending'")
                request=c.fetchall()
                if request:
                    for i in request:
                        print(i)
                    req_id= int(input("Enter request_id:"))
                    decision=input("Enter confirmation approve/reject::")

                    c.execute("update leave_date  set status=? WHERE id=?", (decision,req_id))
                    conn.commit()
                    print("Updated")

                else:
                    print("No Leave Request")
            elif choice==2:
                c.execute("select * from leave_date where status='reject'" )
                print(c.fetchall())
            elif choice==3:
                break
            else:
                print("Invalid Choice")
        except:
            print("Error")

def evaluation():
    while True:
        print("\n--- Evaluation ---\n")
        print("1:ADD MARKS")
        print("2:UPDATE MARKS")
        print("3:DELETE MARKS")
        print("4:VIEW MARKS")
        print("5:BACK")
        try:
            b= int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input.")
            continue
        try:
            if b == 1:
                # MARKS INSERT
                print("\n---Marks Insert---\n")
                roll_no = input("Enter student roll no:")
                try:
                    year = int(input("Enter year:"))
                    maths = int(input("Maths:"))
                    physics = int(input("Physics:"))
                    chemistry = int(input("Chemistry:"))
                    biology = int(input("Biology:"))
                except ValueError:
                    print("Marks and year must be integers.")
                    continue
                c.execute("""insert into Marks (roll_no,year,maths,physics,chemistry,biology)
                VALUES (?,?,?,?,?,?);
                """, (roll_no, year, maths, physics, chemistry, biology))
                conn.commit()
                print("Marks added !!")

            elif b == 2:
                # UPDATE MARKS
                print("\n---Update Marks---\n")
                roll_no = input("Enter student roll no:")
                try:
                    year = int(input("Enter year:"))
                except ValueError:
                    print("Year must be integers.")
                l = ["1.Maths,2.Physics,3.Chemistry,4.Biology"]
                print(l)
                choice = int(input("Enter Your Choice:"))
                if choice == 1:
                    maths = int(input("Enter maths mark:"))
                    c.execute("update Marks  set maths=? WHERE roll_no=? AND year=?", (maths, roll_no, year))
                    conn.commit()
                    print("Successfully updated")

                elif choice == 2:
                    physics = int(input("Enter physics mark:"))
                    c.execute("update Marks  set physics=? WHERE roll_no=? AND year=?", (physics, roll_no, year))
                    conn.commit()
                    print("Successfully updated")

                elif choice == 3:
                    chemistry = int(input("Enter chemistry marks:"))
                    c.execute("update Marks set chemistry=? WHERE roll_no=? AND year=?", (chemistry, roll_no, year))
                    conn.commit()
                    print("Successfully updated")

                elif choice == 4:
                    biology = int(input("Enter biology mark:"))
                    c.execute("update Marks  set biology=? WHERE roll_no=? AND year=?", (biology, roll_no, year))
                    conn.commit()
                    print("Successfully updated")

                else:
                    print("Invalid Choice")

            elif b == 3:
                # DELETE MARKS
                print("\n---Delete Marks---\n")
                roll_no = input("Enter Student roll no:")
                try:
                    year = int(input("Enter year:"))
                except ValueError:
                    print("Year must be integers.")
                c.execute("DELETE  FROM Marks  WHERE roll_no=? AND year=?", (roll_no, year))
                conn.commit()
                print("DELETED")

            elif b == 4:
                while True:
                # VIEW MARKS
                    print("\n---View Marks---\n")
                    print("1:Full list class_wise")
                    print("2:Roll No")
                    print("3:Back")
                    try:
                        a=int(input("Enter your choice: "))
                    except ValueError:
                        print("Invalid input.")
                        continue
                    if a == 1:
                        print("\n---View Marks---\n")
                        try:
                            year = int(input("Enter year:"))
                        except ValueError:
                            print("Year must be integers.")
                        print("id,roll_no,class,Maths, Physics, Chemistry, Biology")
                        c.execute("SELECT * FROM Marks where year=?", (year, ))
                        results = c.fetchall()
                        for i in results:
                            print(i)

                    elif a == 2:

                        d = input("Enter roll no:")
                        print("id,roll_no,class,Maths, Physics, Chemistry, Biology")
                        c.execute("SELECT * FROM Marks  WHERE roll_no=?", (d,))
                        result = c.fetchone()
                        if result:
                            print(result)
                        else:
                            print("No marks found.")
                    elif a == 3:
                        break

                    else:
                        print("Invalid")
            elif b == 5:
                break
            else:
                print("Invalid")

        except:
            print("Error")
def search():
    while True:
        print("\n-----Search Student Details-----\n")
        print("1 = Roll_no")
        print("2 = Year")
        print("3 = Name")
        print("4 = Back")
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input.")
            continue
        try:
            if choice == 1:
                roll_no = input("Enter roll no:")
                c.execute("SELECT * FROM student WHERE s_id=?", (roll_no,))
                result = c.fetchall()
                if result:
                    for i in result:
                        print(i)
                else:
                    print("No student found.")

            elif choice == 2:
                try:
                    year = int(input("Enter year: "))
                except ValueError:
                    print("Year must be a number.")
                    continue
                c.execute("SELECT * FROM student WHERE year=?", (year,))
                result = c.fetchall()
                if result:
                    for i in result:
                        print(i)
                else:
                    print("No student found.")
            elif choice == 3:
                name = input("Enter Name:")
                c.execute("SELECT * FROM student WHERE name=?", (name,))
                result = c.fetchall()
                if result:
                    for i in result:
                        print(i)
                else:
                    print("No student found.")
            elif choice == 4:

                break
            else:
                print("Invalid")
        except:
            print("Error")

while True:
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    try:
        choice =input("Enter your choice: ")
    except ValueError:
        print("Invalid input.")
        continue
    try:
        if choice == "1":
            print("1.Teacher")
            print("2.Student")
            ch = input("Enter your choice: ")
            if ch == "1":
                register_teacher()
            elif ch == "2":
                register_student()
        elif choice == "2":
            login()
            if current_user == "student":
                    students()

            elif current_user == "teacher":
                    teacher()
        elif choice == "3":
            break
        else:
            print("Invalid choice")
    except:
        print("Error")