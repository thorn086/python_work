import cv2
import face_recognition as fac_rec
import os
import datetime
import numpy as np
from _dlib_pybind11.image_dataset_metadata import images

#create DataBase
path ='assets/Employees/'
program_images =[]
employee_names = []
# Filter for image files only
employee_list = [f for f in os.listdir(path) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]

for employee_name in employee_list:
    current_image = cv2.imread(f'{path}{employee_name}')
    if current_image is not None:
        program_images.append(current_image)
        employee_names.append(os.path.splitext(employee_name)[0])

def encode_image(images):
    # load images
    encoded_list = []
    # transform to RGB
    for image in images:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        #encode
        encodings = fac_rec.face_encodings(image)
        if encodings:
            encoded = encodings[0]
            encoded_list.append(encoded)
        else:
            print(f"Warning: No face found in one of the database images.")
    return encoded_list

def record_attendence(person):
    f = open("register.csv", "r+")
    data_list = f.readlines()
    register_names = []
    for line in data_list:
        newcomer = line.split(",")
        register_names.append(newcomer[0])

    if person not in register_names:
        right_now = datetime.datetime.now()
        date = right_now.strftime("%H/%M/%S")
        f.writelines(f"\n{person},{date}")



employee_encodings = encode_image(program_images)

#Find matches to database pictures
capture = cv2.VideoCapture(0)

while True:
    #read captured image from webcam
    success, image = capture.read()

    if not success:
        print("Unable to read camera feed")
        break
    else:
        # Detection process
        captured_face = fac_rec.face_locations(image)
        encoded_captured_face = fac_rec.face_encodings(image, captured_face)

        #search for match
        for face, location_face in zip(encoded_captured_face, captured_face):
            matches = fac_rec.compare_faces(employee_encodings, face)
            face_distances = fac_rec.face_distance(employee_encodings, face)

            if any(matches):
                # Get the index of the best match
                match_index = np.argmin(face_distances)
                name = employee_names[match_index].upper()

                # Draw a rectangle and name on the face
                y1, x2, y2, x1 = location_face
                cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.rectangle(image, (x1, y2 - 35), (x2, y2), (0, 255, 0), cv2.FILLED)
                cv2.putText(image, name, (x1 + 6, y2 - 6), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 2)
                record_attendence(name)
        # Show the webcam feed
        cv2.imshow('Webcam Face Recognition', image)

        # Exit loop when 'q' or Esc is pressed
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

# Cleanup
capture.release()
cv2.destroyAllWindows()




