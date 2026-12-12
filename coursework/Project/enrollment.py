class Enrollment:
    #Represents a student's enrollment in a course.

    def __init__(self, student_id, course_id, enroll_date):
        self.__enrollment_id = None
        self.__student_id = student_id
        self.__course_id = course_id
        self.__enroll_date = enroll_date

    def get_student_id(self):
        return self.__student_id

    def get_course_id(self):
        return self.__course_id

    def get_enroll_date(self):
        return self.__enroll_date
