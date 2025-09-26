from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from student import Student 

class FaceRecognition:
    def __init__(self,root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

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

        title_lbl = Label(bg_img,text="Face Recogintion System",font=("times new roman",35,"bold"),bg = "white", fg = "red")
        title_lbl.place(x=0,y=0,width=1530,height=45)

        #Student databse button and image 
        img2 = Image.open('/Users/harshalsaonerkar/Desktop/python projects/FaceRecognition/database.jpg')
        img2 = img2.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        b1 = Button(bg_img,image= self.photoimg2,command=self.student_details, cursor="hand2")
        b1.place(x=200,y=100,width=220,height=220)

        b1_1 = Button(bg_img,text="Student Details",command=self.student_details ,cursor="hand2",font=("times new roman",20,"bold"),bg = "white", fg = "red")
        b1_1.place(x=200,y=300,width=220,height=40)

        #Face detector button and image 
        img3 = Image.open('/Users/harshalsaonerkar/Desktop/python projects/FaceRecognition/facedetector.jpg')
        img3 = img3.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        b2 = Button(bg_img,image= self.photoimg3, cursor="hand2")
        b2.place(x=500,y=100,width=220,height=220)

        b2_1 = Button(bg_img,text="Face Detector", cursor="hand2",font=("times new roman",20,"bold"),bg = "white", fg = "red")
        b2_1.place(x=500,y=300,width=220,height=40)


        #Attendence
        img4 = Image.open('/Users/harshalsaonerkar/Desktop/python projects/FaceRecognition/attendence.jpg')
        img4 = img4.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(img4)

        b3 = Button(bg_img,image= self.photoimg4, cursor="hand2")
        b3.place(x=800,y=100,width=220,height=220)

        b3_1 = Button(bg_img,text="Attendence", cursor="hand2",font=("times new roman",20,"bold"),bg = "white", fg = "red")
        b3_1.place(x=800,y=300,width=220,height=40)

        #Train data 
        img5 = Image.open('/Users/harshalsaonerkar/Desktop/python projects/FaceRecognition/traindata.png')
        img5 = img5.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg5 = ImageTk.PhotoImage(img5)

        b4 = Button(bg_img,image= self.photoimg5, cursor="hand2")
        b4.place(x=200,y=380,width=220,height=220)

        b4_1 = Button(bg_img,text="Train data", cursor="hand2",font=("times new roman",20,"bold"),bg = "white", fg = "red")
        b4_1.place(x=200,y=600,width=220,height=40)

        #photos 
        img6 = Image.open('/Users/harshalsaonerkar/Desktop/python projects/FaceRecognition/photos.png')
        img6= img6.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg6 = ImageTk.PhotoImage(img6)

        b5 = Button(bg_img,image= self.photoimg6, cursor="hand2")
        b5.place(x=500,y=380,width=220,height=220)

        b5_1 = Button(bg_img,text="Photos", cursor="hand2",font=("times new roman",20,"bold"),bg = "white", fg = "red")
        b5_1.place(x=500,y=600,width=220,height=40)

        #exit
        img7 = Image.open('/Users/harshalsaonerkar/Desktop/python projects/FaceRecognition/exit.jpg')
        img7= img7.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg7 = ImageTk.PhotoImage(img7)

        b6 = Button(bg_img,image= self.photoimg7, cursor="hand2")
        b6.place(x=800,y=380,width=220,height=220)

        b6_1 = Button(bg_img,text="Exit", cursor="hand2",font=("times new roman",20,"bold"),bg = "white", fg = "red")
        b6_1.place(x=800,y=600,width=220,height=40)

    def student_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Student(self.new_window)



        


if __name__ == "__main__": 
    root = Tk()
    obj = FaceRecognition(root)
    root.mainloop()