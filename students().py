class Student:
    def __init__(self, name, roll_no, course, marks):
        # name: string
        # roll_no: string
        # course: string
        # marks: dictionary {subject: score}
        self.name = name
        self.roll_no = roll_no
        self.course = course
        self.marks = marks

    def display_details(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Course:", self.course)

        # Calculate average score
        if len(self.marks) > 0:
            avg = sum(self.marks.values()) / len(self.marks)
        else:
            avg = 0

        print("Marks:", self.marks)
        print("Average Score:", avg)
        return avg
    def is_passed(self, passing_score=40):
        # Check if the student has passed in all subjects
        for score in self.marks.values():
            if score < passing_score:
                return False
        return True
    def update_marks(self, subject, new_score):
        # Update the marks for a specific subject
        if subject in self.marks:
            self.marks[subject] = new_score
        else:
            print(f"Subject {subject} not found in marks.")
    def get_grade(self):
        # Determine the grade based on average score
        avg = sum(self.marks.values()) / len(self.marks) if self.marks else 0

        if avg >= 90:
            return 'A'
        elif avg >= 80:
            return 'B'
        elif avg >= 70:
            return 'C'
        elif avg >= 60:
            return 'D'
        elif avg >= 50:
            return 'E'
        else:
            return 'F'
# Example usage:
if __name__ == "__main__":
    marks = {'Math': 85, 'Science': 78, 'English': 92}
    student = Student("John Doe", "12345", "Computer Science", marks)

    student.display_details()
    print("Passed:", student.is_passed())
    student.update_marks('Science', 88)
    print("Updated Marks:", student.marks)
    print("Grade:", student.get_grade())
