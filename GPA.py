student_score={
    "henrry":81,
    "tawba":33,
    "osama":60,
    "jamella":73,

}
students={}
for key in student_score:
    if(student_score[key]>=90):
        students[key]="outstanding"
    elif (student_score[key]>=81 and student_score[key]<=90 ):
         students[key]= "exceeds expectations"
    elif (student_score[key]>=71 and student_score[key]<=80 ):
         students[key]= "accepted"
    else:
         students[key]= "fail"
for key in students:
     print(key)
     print(students[key])