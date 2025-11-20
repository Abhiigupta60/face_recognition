from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2

class Developer:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")

        self.root.title("face Recognition System")
        
        title_lbl=Label(self.root,text="DEVELOPER",font=("times new roman",35,"bold"),bg="white",fg="blue")
        title_lbl.place(x=0,y=0,width=1530,height=45)
        
        
        img_top=Image.open(r"images/image15.png")
        img_top = img_top.resize((1530, 720), Image.Resampling.LANCZOS)

        self.photoimg_top=ImageTk.PhotoImage(img_top)

        f_lbl=Label(self.root,image=self.photoimg_top)
        f_lbl.place(x=0,y=55,width=1530,height=720)
        
#===================FRAME=====================
       # Main Frame (Centered)        
        main_frame = Frame(f_lbl, bd=2, bg="white")
        main_frame.place(x=1000,y=0,width=500, height=600)

        img_top1 = Image.open(r"images/image21.png")
        img_top1 = img_top1.resize((200, 200), Image.Resampling.LANCZOS)
        self.photoimg_top1 = ImageTk.PhotoImage(img_top1)

        f_lbl = Label(main_frame, image=self.photoimg_top1)
        f_lbl.place(x=300, y=0,width=200, height=200)  # Top center inside main_frame

        
        
#===============DEVELOPER INFORMATION================
        dev_label=Label(main_frame,text="I'M Abhishek Gupta",font=("times new roman",17,"bold"),bg="white")
        dev_label.place(x=0,y=5)
        
        dev_label = Label(
        main_frame,
        text="I am currently pursuing a\n Bachelor Information Technology",
        font=("times new roman", 17, "bold"),bg="white")
        dev_label.place(x=0, y=40)

        
        img2=Image.open(r"images/image22.jpg")
        img2=img2.resize((500,300),Image.Resampling.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)
        
        f_lbl=Label(main_frame,image=self.photoimg2)
        f_lbl.place(x=0,y=210,width=500,height=390)
        


if __name__ == "__main__":
    root = Tk()
    obj = Developer(root)
    root.mainloop()
