import pickle

from student import Student
from course import Course


class DataLoader:
    """Reads student and course data from pickled .dat files and loads data into
    the database. Existing rows should be updated and new rows inserted.
    Each file load is committed as a single transaction.
    """

    def __init__(self, db):
        self.__db = db

    def load_students(self, file_path):
        inserted_count = 0
        updated_count = 0

        # Unpickle the list of student tuples.
        with open(file_path, 'rb') as file:  #<--- Question 2: How do you load the Students and Courses files into the database?
            students = pickle.load(file)

        # Process each student record.
        for record in students:

            student = Student(
                record[0],
                record[1],
                record[2]
            )

            # Update the student if the ID already exists.      <-- Question 2: How do you load the Students and Courses files into the database?
            if self.__db.student_exists(student.get_student_id()):
                self.__db.update_student(student)
                updated_count += 1

            # Insert the student if the ID does not exist.
            else:
                self.__db.add_student(student)
                inserted_count += 1

        # Commit once after all students have been processed.
        self.__db.commit()

        return inserted_count, updated_count

    def load_courses(self, file_path):
        inserted_count = 0
        updated_count = 0

        # Unpickle the list of course tuples.
        with open(file_path, 'rb') as file:
            courses = pickle.load(file)

        # Process each course record.
        for record in courses:

            course = Course(
                record[0],
                record[1],
                record[2],
                record[3]
            )

            # Update the course if the ID already exists.
            if self.__db.course_exists(course.get_course_id()):
                self.__db.update_course(course)
                updated_count += 1

            # Insert the course if the ID does not exist.
            else:
                self.__db.add_course(course)
                inserted_count += 1

        # Commit once after all courses have been processed.
        self.__db.commit()

        return inserted_count, updated_count