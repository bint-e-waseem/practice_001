# math_operations.py
# This module contains reusable functions for grade calculation

def calculate_grade(marks):
    """
    Calculate grade based on marks (0-100)
    Returns: Grade letter and status message
    """
    if marks >= 90:
        return "A+", "Outstanding Performance!"
    elif marks >= 80:
        return "A", "Excellent Performance!"
    elif marks >= 70:
        return "B", "Very Good Performance!"
    elif marks >= 60:
        return "C", "Good Performance!"
    elif marks >= 50:
        return "D", "Satisfactory Performance"
    elif marks >= 40:
        return "E", "Passing but needs improvement"
    else:
        return "F", "Failed - Need to work harder!"

def validate_marks(marks):
    """
    Validate if marks are between 0 and 100
    Returns: Boolean
    """
    return 0 <= marks <= 100

def calculate_percentage(marks, max_marks=100):
    """
    Calculate percentage from marks
    Returns: Percentage value
    """
    if max_marks > 0:
        return (marks / max_marks) * 100
    return 0

def get_grade_status(grade):
    """
    Get status category based on grade
    Returns: Status category string
    """
    if grade in ['A+', 'A']:
        return "Top Performer"
    elif grade in ['B', 'C']:
        return "Good Performer"
    elif grade in ['D', 'E']:
        return "Average Performer"
    elif grade == 'F':
        return "Needs Improvement"
    else:
        return "Unknown"

def format_result(name, marks, grade, status, percentage):
    """
    Format the result for display
    Returns: Formatted string
    """
    return f"""
{'='*50}
              STUDENT RESULT
{'='*50}
Student Name   : {name}
Marks Scored   : {marks}/100
Percentage     : {percentage:.1f}%
Grade          : {grade}
Status         : {status}
Performance    : {get_grade_status(grade)}
{'='*50}
"""
# main.py
# Student Result Management System - Main Program

import math_operations as math_ops

def get_student_name():
    """Get student name from user"""
    while True:
        name = input("\nEnter student name: ").strip()
        if name:
            return name
        else:
            print("Name cannot be empty. Please try again.")

def get_student_marks():
    """Get marks from user with validation"""
    while True:
        try:
            marks = float(input("Enter marks (0-100): "))
            if math_ops.validate_marks(marks):
                return marks
            else:
                print("❌ Marks must be between 0 and 100. Please try again.")
        except ValueError:
            print("❌ Invalid input! Please enter a numeric value.")

def display_result(name, marks):
    """Calculate and display the result"""
    # Calculate grade using imported functions
    grade, status = math_ops.calculate_grade(marks)
    percentage = math_ops.calculate_percentage(marks)
    
    # Format and display result
    result_output = math_ops.format_result(name, marks, grade, status, percentage)
    print(result_output)

def ask_continue():
    """Ask user if they want to continue"""
    while True:
        choice = input("Do you want to enter another student? (y/n): ").lower()
        if choice in ['yes', 'y']:
            return True
        elif choice in ['no', 'n']:
            return False
        else:
            print("Please enter 'y' for yes or 'n' for no.")

def main():
    """Main program loop"""
    # Header
    print("\n" + "="*50)
    print("  🎓 STUDENT RESULT MANAGEMENT SYSTEM  🎓")
    print("="*50)
    
    student_count = 0
    total_marks = 0
    
    while True:
        # Get student information
        name = get_student_name()
        marks = get_student_marks()
        
        # Process and display result
        display_result(name, marks)
        
        # Update statistics
        student_count += 1
        total_marks += marks
        
        # Ask to continue
        if not ask_continue():
            break
    
    # Display summary
    if student_count > 0:
        average = total_marks / student_count
        print("\n" + "="*50)
        print("              📊 SESSION SUMMARY")
        print("="*50)
        print(f"Total Students Processed: {student_count}")
        print(f"Average Marks: {average:.1f}")
        print(f"Class Average Grade: {math_ops.calculate_grade(average)[0]}")
        print("="*50)
    
    print("\n👋 Thank you for using the Student Result Management System!")
    print("Keep learning and growing! 📚")

# Run the program
if __name__ == "__main__":
    main()