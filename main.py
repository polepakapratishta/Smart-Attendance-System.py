import cv2
import csv
from datetime import datetime

# Start webcam
video = cv2.VideoCapture(0)

# Sample student list
students = ["Pratishta", "Rahul", "Ananya"]

# Create/Open CSV file
with open("attendance.csv", "a+", newline="") as file:
    writer = csv.writer(file)

    print("Press 'q' to mark attendance")

    while True:
        ret, frame = video.read()

        # Show camera window
        cv2.imshow("Smart Attendance System", frame)

        # Press 'q' key to mark attendance
        if cv2.waitKey(1) & 0xFF == ord('q'):
            name = input("Enter student name: ")

            if name in students:
                now = datetime.now()
                date = now.strftime("%Y-%m-%d")
                time = now.strftime("%H:%M:%S")

                writer.writerow([name, date, time])
                print(f"Attendance marked for {name}")
            else:
                print("Student not found!")

            break

# Release camera
video.release()
cv2.destroyAllWindows()
