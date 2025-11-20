from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
import tkinter
from student import Student
import os
from train import Train 
from face_recognition import Face_Recognition
from attendence import Attendance
from develope import Developer
from help import Help
from tkinter import messagebox



class Face_Recognition_System:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1500x750+0+0")
        self.root.title("face Recognition System")
        
#====================FIRST IMAGE==========================
        img=Image.open(r"images/image.webp")
        img = img.resize((500, 130), Image.Resampling.LANCZOS.LANCZOS)

        self.photoimg=ImageTk.PhotoImage(img)
        
        f_lbl=Label(self.root,image=self.photoimg)
        f_lbl.place(x=0,y=0,width=500,height=130)
        
#=================== SECOND IMAGE =========================
        img1=Image.open(r"images/image1.webp")
        img1=img1.resize((500,130),Image.Resampling.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)
        
        f_lbl=Label(self.root,image=self.photoimg1)
        f_lbl.place(x=500,y=0,width=500,height=130)
        
#===================== THIRD IMAGE ========================
        img2=Image.open(r"images/image2.jpg")
        img2=img2.resize((500,130),Image.Resampling.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)
        
        f_lbl=Label(self.root,image=self.photoimg2)
        f_lbl.place(x=1000,y=0,width=500,height=130)
        
        
#==================== BACKGROUND IMAGE =======================
        img3=Image.open(r"images/background.jpg")
        img3=img3.resize((1550,1050),Image.Resampling.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)
        
        bg_img=Label(self.root,image=self.photoimg3)
        bg_img.place(x=0,y=130,width=1530,height=710)
        
        title_lbl=Label(bg_img,text="FACE RECOGNITION SYSTEM SOFTWARE",font=("times new roman",35,"bold"),bg="white",fg="red")
        title_lbl.place(x=0,y=0,width=1530,height=45)
        
#=============== STUDENT BUTTON ===================== 
        img4=Image.open(r"images/image3.jpg")
        img4=img4.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg4=ImageTk.PhotoImage(img4)
        
        b1=Button(bg_img,image=self.photoimg4,command=self.student_details,cursor="hand2")
        b1.place(x=200,y=100,width=220,height=220)
        
        
        b1=Button(bg_img,text="STUDENT DETAIL",command=self.student_details,cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1.place(x=200,y=300,width=220,height=40)
        
        
#==================== DETECT FACE BUTTON ===================== 
        img5=Image.open(r"images/image4.webp")
        img5=img5.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg5=ImageTk.PhotoImage(img5)
        
        b1=Button(bg_img,image=self.photoimg5,cursor="hand2",command=self.face_data)
        b1.place(x=500,y=100,width=220,height=220)
        
        
        b1=Button(bg_img,text="Face detector",cursor="hand2",command=self.face_data,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1.place(x=500,y=300,width=220,height=40)
        
        
#==================== ATTENDANCE BUTTON ========================= 
        img6=Image.open(r"images/image5.png")
        img6=img6.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg6=ImageTk.PhotoImage(img6)
        
        b1=Button(bg_img,image=self.photoimg6,cursor="hand2",command=self.Attendance_data)
        b1.place(x=800,y=100,width=220,height=220)
        
        
        b1=Button(bg_img,text="Attendance",cursor="hand2",command=self.Attendance_data,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1.place(x=800,y=300,width=220,height=40)
        
        
#===================== HELP BUTTON ===========================
        img7=Image.open(r"images/image6.jpg")
        img7=img7.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg7=ImageTk.PhotoImage(img7)
        
        b1=Button(bg_img,image=self.photoimg7,cursor="hand2",command=self.help_data)
        b1.place(x=1100,y=100,width=220,height=220)
        
        
        b1=Button(bg_img,text="Help Desk",cursor="hand2",command=self.help_data,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1.place(x=1100,y=300,width=220,height=40)
        
        
#===================== TRAIN BUTTON ========================= 
        img8=Image.open(r"images/image7.webp")
        img8=img8.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg8=ImageTk.PhotoImage(img8)
        
        b1=Button(bg_img,image=self.photoimg8,cursor="hand2",command=self.train_data)
        b1.place(x=200,y=380,width=220,height=220)
        
        
        b1=Button(bg_img,text="Train",cursor="hand2",command=self.train_data,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1.place(x=200,y=580,width=220,height=40)
        
        
#==================== PHOTOS BUTTON ============================ 
        img9=Image.open(r"images/image8.webp")
        img9=img9.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg9=ImageTk.PhotoImage(img9)
        
        b1=Button(bg_img,image=self.photoimg9,cursor="hand2",command=self.open_img)
        b1.place(x=500,y=380,width=220,height=220)
        
        
        b1=Button(bg_img,text="Photos",cursor="hand2",command=self.open_img,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1.place(x=500,y=580,width=220,height=40)
        
#========================== Developer BUTTON ========================== 
        img10=Image.open(r"images/image9.webp")
        img10=img10.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg10=ImageTk.PhotoImage(img10)
        
        b1=Button(bg_img,image=self.photoimg10,cursor="hand2",command=self.develope_data)
        b1.place(x=800,y=380,width=220,height=220)
        
        
        b1=Button(bg_img,text="Developer",cursor="hand2",command=self.develope_data,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1.place(x=800,y=580,width=220,height=40)
        
#======================== Exit BUTTON ================================ 
        img11=Image.open(r"images/image10.jpg")
        img11=img11.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg11=ImageTk.PhotoImage(img11)
        
        b1=Button(bg_img,image=self.photoimg11,cursor="hand2",command=self.iExit)
        b1.place(x=1100,y=380,width=220,height=220)
        
        
        b1=Button(bg_img,text="Developer",cursor="hand2",command=self.iExit,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1.place(x=1100,y=580,width=220,height=40)
        
    def open_img(self):
            os.startfile("data")    
            
    def iExit(self):
        self.iExit=messagebox.askyesno("Face Recognition","Are You Sure Want To Exit",parent=self.root)
        if self.iExit >0:
            self.root.destroy()
        else:
            return
            
# ==================Functions buttons=========================

    def student_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Student(self.new_window)
        
    def train_data(self):
        self.new_window = Toplevel(self.root)
        self.app=Train(self.new_window) 
     
        
    def face_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Face_Recognition(self.new_window)    
        
    def Attendance_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Attendance(self.new_window)
        
    def develope_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Developer(self.new_window)    
        
    def help_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Help(self.new_window)    
        
        
if __name__ == "__main__":
    root=Tk()
    obj=Face_Recognition_System(root)
    root.mainloop()