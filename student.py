from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector 



class Student:
    def __init__(self,root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")


        self.var_dep=StringVar()
        self.var_course=StringVar()
        self.var_year=StringVar() 
        self.var_semester=StringVar()
        self.var_std_id=StringVar()
        self.var_std_name=StringVar()
        self.var_div=StringVar()
        self.var_roll=StringVar()
        self.var_gender=StringVar()
        #self.var_dob=StringVar()
        self.var_email=StringVar()
        self.var_phone=StringVar()
        





        img = Image.open("/Users/harshalsaonerkar/Desktop/python projects/FaceRecognition/i2it.jpg")
        img = img.resize((500,130),Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)
        
        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0,y=0,width=1300,height=130)


        #bg image
        img1 = Image.open('/Users/harshalsaonerkar/Desktop/python projects/FaceRecognition/bgimage.jpg')
        img1 = img1.resize((1530,710),Image.Resampling.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)
        
        bg_img = Label(self.root, image=self.photoimg1)
        bg_img.place(x=0,y=130,width=1530,height=710)

        title_lbl = Label(bg_img,text="Student Management System",font=("times new roman",35,"bold"),bg = "white", fg = "red")
        title_lbl.place(x=0,y=0,width=1530,height=45)


        main_frame = Frame(bg_img,bd=2)
        main_frame.place(x=20,y=50,width=1480,height=600)

        #left label frame
        Left_Frame = LabelFrame(main_frame,bd=2,relief=RIDGE,text="Student Details",font=("times new roman",12,"bold"))
        Left_Frame.place(x=10,y=10,width=660,height=580)

        #current course  label frame
        current_course_Frame = LabelFrame(Left_Frame ,bd=2,relief=RIDGE,text="Current course",font=("times new roman",12,"bold"))
        current_course_Frame.place(x=5,y=10,width=660,height=200)

        dept_label = Label(current_course_Frame,text="Department",font=("times new roman",17,"bold"))
        dept_label.grid(row=0,column=0)

        dept_combo = ttk.Combobox(current_course_Frame,textvariable=self.var_dep,font=("times new roman",17,"bold"),width=17,state="readonly")
        dept_combo["values"] = ("Select Department", "Computer", "IT", "ENTC")
        dept_combo.current(0)
        dept_combo.grid(row=0,column=1) 

        #Course 
        course_label = Label(current_course_Frame,text="Course",font=("times new roman",17,"bold"))
        course_label.grid(row=0, column=2,padx = 2, sticky= W)

        course_combo = ttk.Combobox(current_course_Frame,textvariable=self.var_course,font=("times new roman",17,"bold"),state = "readonly",width=20)
        course_combo["values"] = ("Select course","FE","SE","TE","BE")
        course_combo.current(0)
        course_combo.grid(row=0,column=3,padx=2, pady = 10,sticky = W)

        #Year
        year_label = Label(current_course_Frame,text="Year",font=("times new roman",17,"bold"))
        year_label.grid(row=1, column=0,padx = 2, sticky= W)

        year_combo = ttk.Combobox(current_course_Frame,textvariable=self.var_year,font=("times new roman",17,"bold"),state = "readonly",width=20)
        year_combo["values"] = ("Select Year","2020-21","2021-22","2022-23","2023-24")
        year_combo.current(0)
        year_combo.grid(row=1,column=1,pady = 10,sticky = W)


        #Semester
        sem_label = Label(current_course_Frame,text="Semester",font=("times new roman",17,"bold"))
        sem_label.grid(row=1, column=2,padx = 2, sticky= W)

        sem_combo = ttk.Combobox(current_course_Frame,textvariable=self.var_semester,font=("times new roman",17,"bold"),state = "readonly",width=20)
        sem_combo["values"] = ("Select Semester","Semester-1","Semester-2")
        sem_combo.current(0)
        sem_combo.grid(row=1,column=3,padx=2, pady = 10,sticky = W)

        #Class Student Information
        Student_Frame = LabelFrame(Left_Frame ,bd=2,relief=RIDGE,text="Student Information",font=("times new roman",12,"bold"))
        Student_Frame.place(x=5,y=220,width=660,height=500)

        #student id
        studid_label = Label(Student_Frame,text="Student ID",font=("times new roman",17,"bold"))
        studid_label.grid(row=0, column=0,padx = 2, sticky= W)

        studentID_entry = ttk.Entry(Student_Frame,width=20,textvariable=self.var_std_id,font=("times new roman",17,"bold"))
        studentID_entry.grid(row=0,column=1,padx = 2, sticky= W)

        #student name 
        studname_label = Label(Student_Frame,text="Student Name",font=("times new roman",17,"bold"))
        studname_label.grid(row=0, column=2,padx = 10,pady = 5, sticky= W)

        studentname_entry = ttk.Entry(Student_Frame,width=20,textvariable=self.var_std_name,font=("times new roman",17,"bold"))
        studentname_entry.grid(row=0,column=3,padx = 10,pady=5, sticky= W)

        #Class division
        division_label = Label(Student_Frame,text="Student Division",font=("times new roman",17,"bold"))
        division_label.grid(row=1, column=0,padx = 10,pady = 5, sticky= W)

        division_entry = ttk.Entry(Student_Frame,width=20,textvariable=self.var_div,font=("times new roman",17,"bold"))
        division_entry.grid(row=1,column=1,padx = 10,pady=5, sticky= W)

        #Roll no 
        rollno_label = Label(Student_Frame,text="Student Roll No.",font=("times new roman",17,"bold"))
        rollno_label.grid(row=1, column=2,padx = 10,pady = 5, sticky= W)

        rollno_entry = ttk.Entry(Student_Frame,width=20,textvariable=self.var_roll,font=("times new roman",17,"bold"))
        rollno_entry.grid(row=1,column=3,padx = 10,pady=5, sticky= W)

        #Gender 
        gender_label = Label(Student_Frame,text="Gender",font=("times new roman",17,"bold"))
        gender_label.grid(row=2, column=0,padx = 10,pady = 5, sticky= W)

        gender_entry = ttk.Entry(Student_Frame,width=20,textvariable=self.var_gender,font=("times new roman",17,"bold"))
        gender_entry.grid(row=2,column=1,padx = 10,pady=5, sticky= W)

        #DOB
        #dob_label = Label(Student_Frame,text="Student DOB",font=("times new roman",17,"bold"))
        #dob_label.grid(row=2, column=2,padx = 10,pady = 5, sticky= W)

        #dob_entry = ttk.Entry(Student_Frame,width=20,textvariable=self.var_dob,font=("times new roman",17,"bold"))
        #dob_entry.grid(row=2,column=3,padx = 10,pady=5, sticky= W)

        #email 
        email_label = Label(Student_Frame,text="Email",textvariable=self.var_email,font=("times new roman",17,"bold"))
        email_label.grid(row=3, column=0,padx = 10,pady = 5, sticky= W)

        email_entry = ttk.Entry(Student_Frame,width=20,font=("times new roman",17,"bold"))
        email_entry.grid(row=3,column=1,padx = 10,pady=5, sticky= W)

        #phone number 
        number_label = Label(Student_Frame,text="Phone Number",font=("times new roman",17,"bold"))
        number_label.grid(row=3, column=2,padx = 10,pady = 5, sticky= W)

        number_entry = ttk.Entry(Student_Frame,width=20,textvariable=self.var_phone,font=("times new roman",17,"bold"))
        number_entry.grid(row=3,column=3,padx = 10,pady=5, sticky= W)

        #radio buttons
        self.var_radio1 = StringVar()
        radiobtn1 = ttk.Radiobutton(Student_Frame,variable=self.var_radio1,text="Photo Sample",value="Yes")
        radiobtn1.grid(row=5,column=0)

        radiobtn2 = ttk.Radiobutton(Student_Frame,variable=self.var_radio1,text="No Photo Sample",value="No")
        radiobtn2.grid(row=5,column=1)

        #Buttons frame
        btn_frame = Frame(Student_Frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=0,y=210,width=725,height=50)

        save_btn = Button(btn_frame,text="Save",width=17,command=self.add_data,font=("times new roman",13,"bold"))
        save_btn.grid(row=0,column=0) 

        update_btn = Button(btn_frame,text="Update",width=17,font=("times new roman",13,"bold"))
        update_btn.grid(row=0,column=1) 
        
        delete_btn = Button(btn_frame,text="Delete",width=17,font=("times new roman",13,"bold"))
        delete_btn.grid(row=0,column=2) 

        reset_btn = Button(btn_frame,text="Reset",width=17,font=("times new roman",13,"bold"))
        reset_btn.grid(row=0,column=3) 
        
        #take_photo_btn = Button(btn_frame,text="Take Photo",width=24,font=("times new roman",13,"bold"))
        #take_photo_btn.grid(row=1,column=0)

        #update_photo_btn = Button(btn_frame,text="Update Photo",width=24,font=("times new roman",13,"bold"))
        #update_photo_btn.grid(row=1,column=2) 



        #right label frame
        Right_Frame = LabelFrame(main_frame,bd=2,relief=RIDGE,text="Student Details",font=("times new roman",12,"bold"))
        Right_Frame.place(x=680,y=10,width=660,height=580)


    def add_data(self):
        if self.var_dep.get()=="Select Department" or self.var_std_id.get()=="" or self.var_semester.get()=="":
            messagebox.showerror("Error", "All fields are required",parent= self.root)
        else:
            try:
                conn = mysql.connector.connect(host="localhost",username="root",password="Harshal@456",database="Student")
                my_cursor = conn.cursor()
                my_cursor.execute("insert into students values (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(
                                                                                                    self.var_std_id.get(),
                                                                                                    self.var_course.get(),
                                                                                                    self.var_std_name.get(),
                                                                                                    self.var_div.get(),
                                                                                                    self.var_semester.get(),
                                                                                                    self.var_phone.get(),
                                                                                                    self.var_gender.get(),
                                                                                                    self.var_year.get(),
                                                                                                    #self.var_dob.get(),
                                                                                                    self.var_dep.get(),
                                                                                                    self.var_email.get(),
                                                                                                    self.var_roll.get()
                
                                                                        
                                                                                        ))
                conn.commit()
                conn.close()
                messagebox.showinfo("Success","Details has been added",parent = self.root )
            except Exception as es:
                messagebox.showerror("Error",f"Due to:{str(es)}",parent = self.root)



         
if __name__ == "__main__":
    root = Tk()
    obj = Student(root)
    root.mainloop() 