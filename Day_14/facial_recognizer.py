import cv2
import face_recognition as fac_rec

#Load images
control_pic = fac_rec.load_image_file("assets/Employees/Darren Rose.jpeg")
test_pic = fac_rec.load_image_file("assets/me_side.jpeg")

#transform images to rgb
control_pic = cv2.cvtColor(control_pic, cv2.COLOR_BGR2RGB)
test_pic = cv2.cvtColor(test_pic, cv2.COLOR_BGR2RGB)

#locate control face
face_front_location = fac_rec.face_locations(control_pic)[0]
test_face_location = fac_rec.face_locations(test_pic)[0]
#encode faces
coded_face_front = fac_rec.face_encodings(control_pic)[0]
coded_test_face = fac_rec.face_encodings(test_pic)[0]

#show the location of the control face
cv2.rectangle(control_pic,
              (face_front_location[3], face_front_location[0]),
              (face_front_location[1], face_front_location[2]),
              (255,0,0),
              2)
cv2.rectangle(test_pic,
              (test_face_location[3], test_face_location[0]),
              (test_face_location[1], test_face_location[2]),
              (255,0,0),2)

#Store comparison results
results = fac_rec.compare_faces([coded_face_front], coded_test_face, tolerance=0.45)

#apply the measurement of distance between the faces
distance = fac_rec.face_distance([coded_face_front], coded_test_face)

#show results
cv2.putText(test_pic,
            f'{results} {distance.round(2)}',
            (50, 50),
             cv2.FONT_HERSHEY_COMPLEX,
             1,
             (255,0,0),
             2)
#show images
cv2.imshow("Control", control_pic)
cv2.imshow("Test", test_pic)

#keep the program running
cv2.waitKey(0)

