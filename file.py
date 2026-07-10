def get_student_name():
    """Ask and return student name"""
    name = input("Enter student name: ")
    return name

def get_marks():
    """Ask and return marks (0-100) with validation"""
    while True:
        try:
            marks = float(input("Enter marks (0-100): "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("Invalid marks! Please enter marks between 0 and 100.")
        except ValueError:
            print("Invalid input! Please enter a numeric value.")

def calculate_grade(marks):
    """Calculate grade based on marks"""
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"

def display_result(name, marks, grade):
    """Display the complete result"""
    print("\n" + "="*40)
    print("          STUDENT RESULT")
    print("="*40)
    print(f"Student Name: {name}")
    print(f"Marks Scored: {marks}/100")
    print(f"Grade: {grade}")
    
    # Additional feedback
    if grade == "F":
        print("Status: FAIL - Need Improvement")
    elif grade in ["D", "C"]:
        print("Status: PASS - Satisfactory")
    elif grade in ["B", "A"]:
        print("Status: PASS - Good Performance")
    elif grade == "A+":
        print("Status: PASS - Excellent Performance!")
    print("="*40 + "\n")

def ask_continue():
    """Ask user if they want to continue"""
    while True:
        choice = input("Do you want to enter another student? (yes/no): ").lower()
        if choice in ['yes', 'y']:
            return True
        elif choice in ['no', 'n']:
            return False
        else:
            print("Please enter 'yes' or 'no'.")

def main():
    """Main program loop"""
    print("\n" + "="*40)
    print("  STUDENT RESULT MANAGEMENT SYSTEM")
    print("="*40 + "\n")
    
    student_count = 0
    
    while True:
        # Get student information
        name = get_student_name()
        marks = get_marks()
        
        # Calculate grade
        grade = calculate_grade(marks)
        
        # Display result
        display_result(name, marks, grade)
        
        # Update counter
        student_count += 1
        
        # Ask to continue
        if not ask_continue():
            print(f"\nTotal students processed: {student_count}")
            print("Thank you for using the Student Result Management System!")
            break

# Run the program
if __name__ == "__main__":
    main()
    