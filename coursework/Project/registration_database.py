import sqlite3

from student import Student
from course import Course


class RegistrationDatabase:
    #Handles all SQLite operations for the College Registration System.

    def __init__(self, db_name='registration.db'):
        self.__conn = sqlite3.connect(db_name)  #<---- Question 1: How does your program create its tables and enforce foreign-key integrity?
        self.__conn.execute('PRAGMA foreign_keys = ON')
        self.__cur = self.__conn.cursor()
        self.__create_tables()

    def __create_tables(self):
        # Create the Students table.
        self.__cur.execute('''
            CREATE TABLE IF NOT EXISTS Students (
                StudentID INTEGER PRIMARY KEY,
                Name TEXT NOT NULL,
                Major TEXT NOT NULL
            )
        ''')

        # Create the Courses table.
        self.__cur.execute('''
            CREATE TABLE IF NOT EXISTS Courses (
                CourseID INTEGER PRIMARY KEY,
                Title TEXT NOT NULL,
                Department TEXT NOT NULL,
                Credits INTEGER NOT NULL
            )
        ''')

        # Create the Enrollments table.  <---- Question 1: How does your program create its tables and enforce foreign-key integrity?
        self.__cur.execute('''
            CREATE TABLE IF NOT EXISTS Enrollments ( 
                EnrollmentID INTEGER PRIMARY KEY,
                StudentID INTEGER NOT NULL,
                CourseID INTEGER NOT NULL,
                EnrollDate TEXT NOT NULL,

                FOREIGN KEY (StudentID)
                    REFERENCES Students(StudentID),

                FOREIGN KEY (CourseID)
                    REFERENCES Courses(CourseID),

                UNIQUE (StudentID, CourseID)   
            )
        ''')  #<-- Question 4: How does the program enroll a student and handle invalid IDs and duplicate enrollments? UNIQUE (StudentID, CourseID)  

        self.commit()

    # ---------------- Students ----------------

    def add_student(self, student):
        # Insert a new student into the database. <--- Question 2: How do you load the Students and Courses files into the database?
        self.__cur.execute('''
            INSERT INTO Students (StudentID, Name, Major)
            VALUES (?, ?, ?)
        ''', (
            student.get_student_id(),
            student.get_name(),
            student.get_major()
        ))

    def update_student(self, student):      #<--- Question 2: How do you load the Students and Courses files into the database?
        # Update an existing student's information.
        self.__cur.execute('''
            UPDATE Students
            SET Name = ?, Major = ?
            WHERE StudentID = ?
        ''', (
            student.get_name(),
            student.get_major(),
            student.get_student_id()
        ))

    def student_exists(self, student_id):
        # Check whether the student exists.
        self.__cur.execute('''
            SELECT StudentID
            FROM Students
            WHERE StudentID = ?
        ''', (student_id,))

        return self.__cur.fetchone() is not None

    def get_all_students(self):
        # Return all students as Student objects.
        self.__cur.execute('''
            SELECT StudentID, Name, Major
            FROM Students
            ORDER BY StudentID
        ''')

        students = []

        for row in self.__cur.fetchall():
            student = Student(row[0], row[1], row[2])
            students.append(student)

        return students

    # ---------------- Courses ----------------

    def add_course(self, course):
        # Insert a new course into the database.
        self.__cur.execute('''
            INSERT INTO Courses (
                CourseID, Title, Department, Credits
            )
            VALUES (?, ?, ?, ?)
        ''', (
            course.get_course_id(),
            course.get_title(),
            course.get_department(),
            course.get_credits()
        ))

    def update_course(self, course):
        # Update an existing course.
        self.__cur.execute('''
            UPDATE Courses
            SET Title = ?, Department = ?, Credits = ?
            WHERE CourseID = ?
        ''', (
            course.get_title(),
            course.get_department(),
            course.get_credits(),
            course.get_course_id()
        ))

    def course_exists(self, course_id):
        # Check whether the course exists.
        self.__cur.execute('''
            SELECT CourseID
            FROM Courses
            WHERE CourseID = ?
        ''', (course_id,))

        return self.__cur.fetchone() is not None

    def get_all_courses(self):
        # Return all courses as Course objects.
        self.__cur.execute('''
            SELECT CourseID, Title, Department, Credits
            FROM Courses
            ORDER BY CourseID
        ''')

        courses = []

        for row in self.__cur.fetchall():
            course = Course(
                row[0],
                row[1],
                row[2],
                row[3]
            )

            courses.append(course)

        return courses

    # ---------------- Enrollments ----------------

    def add_enrollment(self, enrollment): 
        # Insert a new enrollment.
        try:
            self.__cur.execute('''
                INSERT INTO Enrollments (
                    StudentID, CourseID, EnrollDate
                )
                VALUES (?, ?, ?)
            ''', (
                enrollment.get_student_id(),
                enrollment.get_course_id(),
                enrollment.get_enroll_date()
            ))

            self.commit()

        except sqlite3.IntegrityError:   #<-- Question 5: Where does your code catch database exceptions, and what happens to the transaction?
            self.rollback()
            raise

        except sqlite3.Error:
            self.rollback()
            raise

    def get_all_enrollments(self):
        # Return student names and course titles.
        self.__cur.execute('''
            SELECT Students.Name, Courses.Title
            FROM Enrollments

            INNER JOIN Students
                ON Enrollments.StudentID = Students.StudentID

            INNER JOIN Courses
                ON Enrollments.CourseID = Courses.CourseID

            ORDER BY Students.Name, Courses.Title
        ''')

        return self.__cur.fetchall()

    def get_students_in_course(self, course_id):
        # Retrieve the course title.
        self.__cur.execute('''
            SELECT Title
            FROM Courses
            WHERE CourseID = ?
        ''', (course_id,))

        course = self.__cur.fetchone()

        if course is None:
            return None, []

        course_title = course[0]

        # Retrieve students enrolled in the course.
        self.__cur.execute('''
            SELECT Students.Name
            FROM Students

            INNER JOIN Enrollments
                ON Students.StudentID = Enrollments.StudentID

            WHERE Enrollments.CourseID = ?

            ORDER BY Students.Name
        ''', (course_id,))

        students = []

        for row in self.__cur.fetchall():
            students.append(row[0])

        return course_title, students

    def get_courses_for_student(self, student_id): #<-- Question 3: Show one query that joins two tables and explain how the WHERE clause connects them.
        # Retrieve the student's name.
        self.__cur.execute('''
            SELECT Name
            FROM Students
            WHERE StudentID = ?
        ''', (student_id,))

        student = self.__cur.fetchone()

        if student is None:
            return None, []

        student_name = student[0]

        # Retrieve courses taken by the student.
        self.__cur.execute('''
            SELECT Courses.Title
            FROM Courses

            INNER JOIN Enrollments
                ON Courses.CourseID = Enrollments.CourseID

            WHERE Enrollments.StudentID = ?

            ORDER BY Courses.Title
        ''', (student_id,))

        courses = []

        for row in self.__cur.fetchall():
            courses.append(row[0])

        return student_name, courses

    # ---------------- Transaction control ----------------

    def commit(self):   #<-- Question 5: Where does your code catch database exceptions, and what happens to the transaction?
        # Save pending changes.
        self.__conn.commit()

    def rollback(self):
        # Undo uncommitted changes.
        self.__conn.rollback()

    def close(self):
        # Close the database connection.
        self.__conn.close()