
from pathlib import Path

GRADES_FILE = Path(__file__).resolve().parent /"grades.csv"

TEST_WEIGHT = 0.3
EXAM_WEIGHT = 0.3
DISCUSSION_WEIGHT = 0.2
PROJECT_WEIGHT = 0.2


def main():
    """Read the grades file, compute each student's weighted final
    grade, and print a summary of how many students fall into each
    grade range.

    # TODO - Read GRADES_FILE and build a list of each student's
    #        weighted final grade (skip the header row, and use
    #        process_row() to do the per-student work).
    # TODO - Pass that list to analyze_grade() to print the summary.
    # TODO - Use try/except to handle a missing file and any other
    #        errors that can occur while reading or processing it.
    """

    # Create an empty list for the final grades.
    weight_final_list = []

    try:
        # Open and read the grades file.
        with open(GRADES_FILE, 'r') as grades_file:
            lines = grades_file.readlines()

        # Skip the header row.
        for line in lines[1:]:

            # Remove whitespace and skip empty lines.
            if line.strip() != '':

                # Separate the row into a list.
                row = line.strip().split(',')

                # Check that the row has 11 columns.
                if len(row) == 11:

                    try:
                        # Calculate the student's final grade.
                        final_grade = process_row(row)

                        # Add the final grade to the list.
                        weight_final_list.append(final_grade)

                    except ValueError:
                        print('Error: Invalid score found in the file.')

                else:
                    print('Error: Invalid number of columns.')

        # Analyze the final grades.
        analyze_grade(weight_final_list)

    except FileNotFoundError:
        print('Error: grades.csv file was not found.')

    except OSError:
        print('Error: Could not read grades.csv.')


def process_row(row):
    """Given one row from the grades file, return that student's
    weighted final grade (bypass the Name and StudentID columns)."""
    # TODO - Implement this function.

    # Calculate the average for each subject.
    test_avg = average_subject(row[2:6])
    exam_avg = average_subject(row[6:8])
    discussion_avg = average_subject(row[8:10])

    # Convert the project score to a float.
    project_score = float(row[10])

    # Calculate and return the weighted final grade.
    return weight_final(test_avg, exam_avg,
                        discussion_avg, project_score)


def average_subject(subject_list):
    """Return the average of the scores in subject_list."""
    # TODO - Implement this function.

    # Initialize the total.
    total = 0.0

    # Add each score to the total.
    for score in subject_list:
        total += float(score)

    # Calculate the average.
    average = total / len(subject_list)

    return average


def weight_final(test_avg, exam_avg, discussion_avg, project_score):
    """Return a student's weighted final grade, combining the test,
    exam, discussion, and project scores using the weight constants
    declared above."""
    # TODO - Implement this function.

    # Calculate the weighted final grade.
    final_grade = (
        test_avg * TEST_WEIGHT +
        exam_avg * EXAM_WEIGHT +
        discussion_avg * DISCUSSION_WEIGHT +
        project_score * PROJECT_WEIGHT
    )

    return final_grade


def analyze_grade(weight_final_list):
    """Count and print how many students fall into each grade range:
    90 or above, 80-89, 70-79, 60-69, and below 60."""
    # TODO - Implement this function.

    # Initialize the grade counters.
    grade_a = 0
    grade_b = 0
    grade_c = 0
    grade_d = 0
    grade_f = 0

    # Check each student's final grade.
    for grade in weight_final_list:

        if grade >= 90:
            grade_a += 1

        elif grade >= 80:
            grade_b += 1

        elif grade >= 70:
            grade_c += 1

        elif grade >= 60:
            grade_d += 1

        else:
            grade_f += 1

    # Display the grade statistics.
    print('Grade Statistics')
    print('--------------------')
    print(f'Number of students with final grade 90 and above: {grade_a}')
    print(f'Number of students with final grade 80-89: {grade_b}')
    print(f'Number of students with final grade 70-79: {grade_c}')
    print(f'Number of students with final grade 60-69: {grade_d}')
    print(f'Number of students with final grade Below 60: {grade_f}')


if __name__ == "__main__":
    main()
