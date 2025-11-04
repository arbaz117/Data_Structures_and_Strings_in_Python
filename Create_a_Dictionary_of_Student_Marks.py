# Yeh program ek dictionary banata hai jisme students ke naam aur unke marks hote hain.
def student_marks():
    # Ek dictionary bana rahe hain jahan student ke naam (string) keys hain
    # aur unke marks (integer) values hain
    marks = {
        "Alice": 90,
        "Bob": 75,
        "Charlie": 88,
        "David": 92,
        "Eve": 79
    }

    # User se student ka naam pooch rahe hain aur usse student_name variable mein store kar rahe hain
    student_name = input("Enter student's name: ")

    # Check kar rahe hain ki jo naam user ne input kiya hai,
    # woh 'marks' dictionary mein key ke roop mein  hai ya nahi
    if student_name in marks:
        # Agar naam dictionary mein mil jata hai,
        # toh us student ke marks display kar rahe hain.
        # f-string ka use kar rahe hain variables ko string mein include karne ke liye.
        print(f"{student_name}'s marks: {marks[student_name]}")
    else:
        # Agar naam dictionary mein nahi milta hai,
        # toh ek appropriate message display kar rahe hain.
        print(f"Student '{student_name}' not found.")

# student_marks function ko call kar rahe hain takay program run ho
student_marks()
