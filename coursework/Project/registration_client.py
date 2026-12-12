import sqlite3
import pickle
import datetime

from registration_database import RegistrationDatabase
from data_loader import DataLoader
from enrollment import Enrollment

DATABASE_NAME = 'registration.db'
STUDENTS_FILE = 'data/students.dat'
COURSES_FILE = 'data/courses.dat'


def main():
    # Create the RegistrationDatabase and DataLoader objects.
    db = None

    try:
        db = RegistrationDatabase(DATABASE_NAME)
        loader = DataLoader(db)

        # Load courses and students when the program starts.
        students_loaded = load_students(loader, db)
        courses_loaded = load_courses(loader, db)

        if not students_loaded or not courses_loaded:
            print('Unable to load the required data files.')
            return

        # Display the menu until the user exits.
        while True:
            display_menu()
            choice = read_int('Enter your choice: ')

            if choice is None:
                continue

            try:
                if choice == 1:
                    enroll_student(db)

                elif choice == 2:
                    view_all_students(db)

                elif choice == 3:
                    view_all_courses(db)

                elif choice == 4:
                    view_all_enrollments(db)

                elif choice == 5:
                    view_students_in_course(db)

                elif choice == 6:
                    view_courses_for_student(db)

                elif choice == 7:
                    print('Exiting the College Registration System.')
                    break

                else:
                    print('Invalid choice. Please select 1 through 7.')

            except sqlite3.Error as error:
                db.rollback()
                print(f'Database error: {error}')

    except sqlite3.Error as error:
        if db is not None:
            db.rollback()

        print(f'Database error: {error}')

    finally:
        if db is not None:
            db.close()


def display_menu():
    print('\n===== College Registration System =====')
    print('1. Enroll a student in a course')
    print('2. View all students')
    print('3. View all courses')
    print('4. View all enrollments')
    print('5. View students in a course')
    print('6. View courses for a student')
    print('7. Exit')


def read_int(prompt):
    # Read and validate integer input.
    try:
        return int(input(prompt))

    except ValueError:
        print('Invalid input. Please enter a whole number.')
        return None


def load_students(loader, db):
    try:
        inserted, updated = loader.load_students(STUDENTS_FILE)

        print(f'Students loaded: {inserted} added, {updated} updated.')

        return True

    except (OSError, pickle.PickleError, EOFError,
            TypeError, ValueError, IndexError, sqlite3.Error) as error:

        db.rollback()
        print(f'Error loading students: {error}')

        return False


def load_courses(loader, db):
    try:
        inserted, updated = loader.load_courses(COURSES_FILE)

        print(f'Courses loaded: {inserted} added, {updated} updated.')

        return True

    except (OSError, pickle.PickleError, EOFError,
            TypeError, ValueError, IndexError, sqlite3.Error) as error:

        db.rollback()
        print(f'Error loading courses: {error}')

        return False


def enroll_student(db):
    # Show the students and courses.
    view_all_students(db)
    view_all_courses(db)

    # Read and validate StudentID.
    student_id = read_int('\nEnter StudentID: ')

    if student_id is None:
        return

    if not db.student_exists(student_id): #<-- Question 4: How does the program enroll a student and handle invalid IDs and duplicate enrollments?
        print('Invalid StudentID. Student does not exist.')
        return

    # Read and validate CourseID.
    course_id = read_int('Enter CourseID: ')

    if course_id is None:
        return

    if not db.course_exists(course_id):   #<-- Question 4: How does the program enroll a student and handle invalid IDs and duplicate enrollments?
        print('Invalid CourseID. Course does not exist.')
        return

    # Create the enrollment using today's date.
    enroll_date = datetime.date.today().isoformat()  #<-- Question 4: How does the program enroll a student and handle invalid IDs and duplicate enrollments?

    enrollment = Enrollment(
        student_id,
        course_id,
        enroll_date
    )

    try:
        db.add_enrollment(enrollment)
        print('Student enrolled successfully.')

    except sqlite3.IntegrityError as error:
        db.rollback()

        if 'UNIQUE constraint failed' in str(error):
            print('Duplicate enrollment. Student is already enrolled in this course.')

        else:
            print(f'Enrollment constraint error: {error}')

    except sqlite3.Error as error:
        db.rollback()
        print(f'Error enrolling student: {error}')


def view_all_students(db):
    print('\n===== All Students =====')

    students = db.get_all_students()

    if not students:
        print('No students found.')
        return

    for student in students:
        print(f'ID: {student.get_student_id()} | '
              f'Name: {student.get_name()} | '
              f'Major: {student.get_major()}')


def view_all_courses(db):
    print('\n===== All Courses =====')

    courses = db.get_all_courses()

    if not courses:
        print('No courses found.')
        return

    for course in courses:
        print(f'ID: {course.get_course_id()} | '
              f'Title: {course.get_title()} | '
              f'Department: {course.get_department()} | '
              f'Credits: {course.get_credits()}')


def view_all_enrollments(db):
    print('\n===== All Enrollments =====')

    enrollments = db.get_all_enrollments()

    if not enrollments:
        print('No enrollments found.')
        return

    for student_name, course_title in enrollments:
        print(f'Student: {student_name}   Course: {course_title}')


def view_students_in_course(db):
    view_all_courses(db)

    course_id = read_int('\nEnter CourseID: ')

    if course_id is None:
        return

    course_title, students = db.get_students_in_course(course_id)

    if course_title is None:
        print('Invalid CourseID. Course does not exist.')
        return

    print(f'\nStudents enrolled in {course_title}:')

    if not students:
        print('No students enrolled in this course.')
        return

    for student_name in students:
        print(student_name)


def view_courses_for_student(db):
    view_all_students(db)

    student_id = read_int('\nEnter StudentID: ')

    if student_id is None:
        return

    student_name, courses = db.get_courses_for_student(student_id)

    if student_name is None:
        print('Invalid StudentID. Student does not exist.')
        return

    print(f'\nCourses for {student_name}:')

    if not courses:
        print('Student is not enrolled in any courses.')
        return

    for course_title in courses:
        print(course_title)


# Execute the main function.
if __name__ == '__main__':
    main()