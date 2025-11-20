from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
from student import Student
import os
from train import Train 
from face_recognition import Face_Recognition
from attendence import Attendance
import mysql.connector


def main():
    win=Tk()
    app=Login_Window(win)
    win.mainloop()


class Login_Window:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        self.root.geometry("1530x790+0+0")  # Set size of window

#================ Load and resize the background image to fit the window =========================
        bg_img = Image.open(r"C:\Users\lenovo\OneDrive\Desktop\aman project\face_recognition_system\images\image20.png")
        bg_img = bg_img.resize((1530, 790), Image.LANCZOS)
        self.bg = ImageTk.PhotoImage(bg_img)

#============================ Set image as label =======================================
        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)

        frame=Frame(self.root,bg="black")
        frame.place(x=610,y=170,width=340,height=450)
        
        img1=Image.open(r"images/image18.jpg")      # error
        img1=img1.resize((100,100),Image.Resampling.LANCZOS)
        self.photoimage1=ImageTk.PhotoImage(img1)
        lblimg1=Label(image=self.photoimage1,bg="black",borderwidth=0)
        lblimg1.place(x=730,y=175,width=100,height=100)
        
        get_str=Label(frame,text="Login Page",font=("time new roman",20,"bold"),fg="white",bg="black")
        get_str.place(x=95,y=100)
        
#===========================LABEL=================================
    
        username=lbl=Label(frame,text="Username",font=("time new roman",15,"bold"),fg="white",bg="black")
        username.place(x=70,y=155)
        
        self.textuser=ttk.Entry(frame,font=("time new roman",15,"bold"))
        self.textuser.place(x=40,y=180,width=270)
        
        password=lbl=Label(frame,text="Password",font=("time new roman",15,"bold"),fg="white",bg="black")
        password.place(x=70,y=225)
        
        self.textpass=ttk.Entry(frame,font=("time new roman",15,"bold"),show="*")
        self.textpass.place(x=40,y=250,width=270)
        
#======================LABEL IMAGE=================================
        img2=Image.open(r"images/image18.jpg")      # error
        img2=img2.resize((25,25),Image.Resampling.LANCZOS)
        self.photoimage2=ImageTk.PhotoImage(img2)
        lblimg1=Label(image=self.photoimage2,bg="black",borderwidth=0)
        lblimg1.place(x=650,y=323,width=25,height=25)
        
        
        img3=Image.open(r"images/image19.png")      # error
        img3=img3.resize((25,25),Image.Resampling.LANCZOS)
        self.photoimage3=ImageTk.PhotoImage(img3)
        lblimg1=Label(image=self.photoimage3,bg="black",borderwidth=0)
        lblimg1.place(x=650,y=395,width=25,height=25)
        
        loginbtn=Button(frame,command=self.login,text="Login",font=("time new roman",15,"bold"),bd=3,relief=RIDGE,fg="white",bg="red",activeforeground="white",activebackground="red")
        loginbtn.place(x=110,y=300,width=120,height=35)
        
#============================Registerbutton =========================================
        registerbtn=Button(frame,text="New User Register",command=self.register_window,font=("times new roman",10,"bold"),borderwidth=0,fg="white",bg="black",activeforeground="white",activebackground="black")
        registerbtn.place(x=15,y=350,width=160)
        
#===========================forget password ==========================================
        forgetbtn=Button(frame,text="Forget Password",command=self.forgot_password_window,font=("times new roman",10,"bold"),borderwidth=0,fg="white",bg="black",activeforeground="white",activebackground="black")
        forgetbtn.place(x=10,y=370,width=160)
        
    def register_window(self):
        self.new_root = Toplevel(self.root)    
        self.app=Register(self.root)    
    
    
    def login(self):
        if self.textuser.get()=="" or self.textpass.get()=="":               
            messagebox.showerror("Error","all field required")
        elif self.textuser.get()=="kapu" and self.textpass.get()=="ashu":
            messagebox.showinfo("Success","Welcome to MY Project")
        else:
            conn=mysql.connector.connect(host="localhost",user="root",password="12345",database="mydata")
            my_cursor=conn.cursor()
            my_cursor.execute("select * from register where email=%s and password=%s",(
                                                                                       self.textuser.get(),
                                                                                       self.textpass.get()
                                                                                
                                                                                       ))
            row=my_cursor.fetchone()
            if row==None:
                messagebox.showerror("Error","Invalid Username & Password")
            else:
                open_main=messagebox.askyesno("YesNo","Access Only Admin")
                if open_main>0:
                    self.root=Toplevel(self.root)        
                    self.app=Face_Recognition_System( self.root)    
                else:
                    if not open_main:
                        return
            conn.commit()
            conn.close()
    
#=========================Reset Password========================
    def reset_pass(self):   
        if self.combo_security_Q.get()=="Select":
            messagebox.showerror("Error","Select security Quetion")
        elif self.text_security.get()=="":
            messagebox.showerror("Error","Please Enter the Answer")
        elif self.text_newpass.get()=="":
            messagebox.showerror("Error","Please Enter the new Password")
        else:
            conn=mysql.connector.connect(host="localhost",user="root",password="12345",database="mydata")
            my_cursor=conn.cursor()
            query=("Select * from register where email=%s and securityQ=%s and securityA=%s")
            value = (self.textuser.get(), self.combo_security_Q.get(), self.text_security.get())

            my_cursor.execute(query,value)
            row=my_cursor.fetchone()
            if row==None:
                messagebox.showerror("Error","Please Enter Correct Answer")
            else:
                query = "UPDATE register SET password=%s WHERE email=%s"
                value = (self.text_newpass.get(), self.textuser.get())
                my_cursor.execute(query, value)

                
                conn.commit()
                conn.close()
                messagebox.showinfo("Info","Your password has been reset,please login new password")
            
            
#=========================Forget Password Window===========================     
                    
    def forgot_password_window(self):
        if self.textuser.get()=="":
            messagebox.showerror("Error","please enter the Email address TO Reset Password")
        else:
            conn=mysql.connector.connect(host="localhost",user="root",password="12345",database="mydata")
            my_cursor = conn.cursor()
            query=("select * from register where email=%s")
            value=(self.textuser.get(),)
            my_cursor.execute(query,value)
            row=my_cursor.fetchone()
           
            if row==None:
                messagebox.showerror("My Error","Please Enter the Valid User Name")
            else:
                conn.close()
                self.root2=Toplevel()
                self.root2.title("forgot Password")
                self.root2.geometry("340x450+610+170")
                
                l=Label(self.root2,text="Forgot Password",font=("times new roman",20,"bold"),fg="red",bg="white")
                l.place(x=0,y=10,relwidth=1) 
                
                
                security_Q=Label(self.root2,text="Select Security Question",font=("time new roman",15,"bold"),bg="white",fg="black")
                security_Q.place(x=50,y=80)
        
                self.combo_security_Q=ttk.Combobox(self.root2,font=("times new roman",15,"bold"),state="readonly")
                self.combo_security_Q["value"] = ("Select","Your name","Your pet name","Your top")
                self.combo_security_Q.place(x=50,y=110,width=250)
                self.combo_security_Q.current(0)
        
        
                security_A=Label(self.root2,text="security Answer",font=("times new roman",15,"bold"),bg="white",fg="black")
                security_A.place(x=50,y=150)
        
        
                self.text_security=ttk.Entry(self.root2,font=("times new roman",15))
                self.text_security.place(x=50,y=180,width=250)
               
                
                new_password=Label(self.root2,text="New Password",font=("times new roman",15,"bold"),bg="white",fg="black")
                new_password.place(x=50,y=220)
        
        
                self.text_newpass=ttk.Entry(self.root2,font=("times new roman",15),show="*")
                self.text_newpass.place(x=50,y=250,width=250)        
                                                                    
                btn=Button(self.root2,text="Reset",command=self.reset_pass,font=("times new roman",15,"bold"),fg="white",bg="green")
                btn.place(x=100,y=290)                
            
class Register:
     def __init__(self,root):
        self.root=root
        self.root.title("Register")
        self.root.geometry("1600x900+0+0")
        
#====================Variable====================

        self.var_fname=StringVar()  
        self.var_lname=StringVar()  
        self.var_contact=StringVar()  
        self.var_email=StringVar()  
        self.var_securityQ=StringVar()  
        self.var_securityA=StringVar()  
        self.var_pass=StringVar()  
        self.var_confpass=StringVar()  
      
#==================MAIN FRAME======================== 
        frame=Frame(self.root,bg="white")
        frame.place(x=520,y=100,width=800,height=550)
        
#==================REGISTER============================       
        register_lbl=Label(frame,text="Register Here",font=("time new roman",20,"bold"),fg="darkgreen",bg="white")      
        register_lbl.place(x=20,y=20)
        
#===================LABEL ANS ENTRY ===================
        fname=Label(frame,text="First Name",font=("time new roman",15,"bold"),bg="white") 
        fname.place(x=50,y=100)
        
        fname_entry=ttk.Entry(frame,textvariable=self.var_fname,font=("time new roman",15,"bold"))
        fname_entry.place(x=50,y=130,width=250)

        l_name=Label(frame,text="Last Name",font=("time new roman",15,"bold"),bg="white",fg="black") 
        l_name.place(x=370,y=100)

        self.txt_lname=ttk.Entry(frame,textvariable=self.var_lname,font=("time new roman",15))
        self.txt_lname.place(x=370,y=130,width=250)


#...............ROW 2................... 

        contact=Label(frame,text="Contact No",font=("time new roman",15,"bold"),bg="white",fg="black") 
        contact.place(x=50,y=170)

        self.txt_contact=ttk.Entry(frame,textvariable=self.var_contact,font=("time new roman",15))
        self.txt_contact.place(x=50,y=200,width=250)
        

        email=Label(frame,text="Email",font=("time new roman",15,"bold"),bg="white",fg="black") 
        email.place(x=370,y=170)

        self.txt_email=ttk.Entry(frame,textvariable=self.var_email,font=("time new roman",15))
        self.txt_email.place(x=370,y=200,width=250)
        
#............ROW 3................................................................

        security_Q=Label(frame,text="Select Security Question",font=("time new roman",15,"bold"),bg="white",fg="black")
        security_Q.place(x=50,y=240)
        
        self.combo_security_Q=ttk.Combobox(frame,textvariable=self.var_securityQ,font=("times new roman",15,"bold"),state="readonly")
        self.combo_security_Q["value"] = ("Select","Your name","Your pet name","Your top")
        self.combo_security_Q.place(x=50,y=270,width=250)
        self.combo_security_Q.current(0)
        
        
        security_A=Label(frame,textvariable=self.var_securityA,text="security Answer",font=("times new roman",15,"bold"),bg="white",fg="black")
        security_A.place(x=370,y=240)
        
        
        self.text_security=ttk.Entry(frame,font=("times new roman",15))
        self.text_security.place(x=370,y=270,width=250)
        
#...............ROW 4..............................................................

        paswd=Label(frame,text="Password",font=("time new roman",15,"bold"),bg="white",fg="black") 
        paswd.place(x=50,y=310)

        self.txt_paswd=ttk.Entry(frame,textvariable=self.var_pass,font=("time new roman",15),show="*")
        self.txt_paswd.place(x=50,y=340,width=250)
        
        confirm_pswd=Label(frame,text="Confirm Password",font=("time new roman",15,"bold"),bg="white",fg="black") 
        confirm_pswd.place(x=370,y=310)

        self.txt_confirm_pswd=ttk.Entry(frame,textvariable=self.var_confpass,font=("time new roman",15),show="*")
        self.txt_confirm_pswd.place(x=370,y=340,width=250)
        
#==============CHECK BUTTON=============================
        self.var_check=IntVar()
        checkbtn=Checkbutton(frame,variable=self.var_check,text="I Agree The Term And Condition",font=("times new roman",12,"bold"),onvalue=1,offvalue=0)
        checkbtn.place(x=50,y=380)
        
#===============Button=================================
 
        img=Image.open(r"C:\Users\lenovo\OneDrive\Desktop\aman project\face_recognition_system\images\image16.jpg")
        img=img.resize((200,50),Image.Resampling.LANCZOS)
        self.photoimage=ImageTk.PhotoImage(img)
        b1=Button(frame,image=self.photoimage,command=self.register_dat,borderwidth=0,cursor="hand2",font=("times new roman",15,"bold"))
        b1.place(x=10,y=420,width=200)

        
        # img1=Image.open(r"C:\Users\lenovo\OneDrive\Desktop\aman project\face_recognition_system\images\image17.jpg")
        # img1=img1.resize((200,50),Image.Resampling.LANCZOS)
        # self.photoimage1=ImageTk.PhotoImage(img1)
        # b1=Button(frame,image=self.photoimage1,borderwidth=0,cursor="hand2",font=("times new roman",15,"bold"))
        # b1.place(x=330,y=420,width=200)
        
#=====================Function Declaration===============================

     def register_dat(self):                   
        if self.var_fname.get()=="" or self.var_email.get()=="" or self.var_securityQ.get()=="Select":
           messagebox.showerror("Error","All Field Are Required")
        elif self.var_pass.get()!=self.var_confpass.get():
                messagebox.showerror("Error","Password & Confirm Password Must Be Same")
        elif self.var_check.get()==0:
                messagebox.showerror("Error","Please Agree Or Terms And Condition")
        else:
            conn=mysql.connector.connect(host="localhost",user="root",password="12345",database="mydata")
            my_cursor=conn.cursor()
            query=("select * from register where email=%s")
            value=(self.var_email.get(),)
            my_cursor.execute(query,value)
            row=my_cursor.fetchone()
            if row!=None:
                    messagebox.showerror("Error","User Already Exist, Please Try Another Email")
            else:
                my_cursor.execute("insert into register values(%s,%s,%s,%s,%s,%s,%s)",(
                        
                                                                                        self.var_fname.get(),
                                                                                        self.var_lname.get(),
                                                                                        self.var_contact.get(),
                                                                                        self.var_email.get(),
                                                                                        self.var_securityQ.get(),
                                                                                        self.var_securityA.get(),
                                                                                        self.var_pass.get()
                                                                                        
                                                                                         ))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success","Register Successfilly")
                        
class Face_Recognition_System:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1500x750+0+0")
        self.root.title("face Recognition System")
        
#======================== FIRST IMAGE ========================
        img=Image.open(r"images/image.webp")
        img = img.resize((500, 130), Image.Resampling.LANCZOS.LANCZOS)

        self.photoimg=ImageTk.PhotoImage(img)
        
        f_lbl=Label(self.root,image=self.photoimg)
        f_lbl.place(x=0,y=0,width=500,height=130)
        
#=========================== SECOND IMAGE ===================
        img1=Image.open(r"images/image1.webp")
        img1=img1.resize((500,130),Image.Resampling.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)
        
        f_lbl=Label(self.root,image=self.photoimg1)
        f_lbl.place(x=500,y=0,width=500,height=130)
        
#========================== THIRD IMAGE ========================
        img2=Image.open(r"images/image2.jpg")
        img2=img2.resize((500,130),Image.Resampling.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)
        
        f_lbl=Label(self.root,image=self.photoimg2)
        f_lbl.place(x=1000,y=0,width=500,height=130)
        
        
        
        
#========================== BACKGROUND IMAGE ============================
        img3=Image.open(r"images/background.jpg")
        img3=img3.resize((1550,1050),Image.Resampling.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)
        
        bg_img=Label(self.root,image=self.photoimg3)
        bg_img.place(x=0,y=130,width=1530,height=710)
        
        title_lbl=Label(bg_img,text="FACE RECOGNITION SYSTEM SOFTWARE",font=("times new roman",35,"bold"),bg="white",fg="red")
        title_lbl.place(x=0,y=0,width=1530,height=45)
        
#====================== STUDENT BUTTON =================================
        img4=Image.open(r"images/image3.jpg")
        img4=img4.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg4=ImageTk.PhotoImage(img4)
        
        b1=Button(bg_img,image=self.photoimg4,command=self.student_details,cursor="hand2")
        b1.place(x=200,y=100,width=220,height=220)
        
        
        b1=Button(bg_img,text="STUDENT DETAIL",command=self.student_details,cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1.place(x=200,y=300,width=220,height=40)
        
        
#====================== DETECT FACE BUTTON ================================ 
        img5=Image.open(r"images/image4.webp")
        img5=img5.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg5=ImageTk.PhotoImage(img5)
        
        b1=Button(bg_img,image=self.photoimg5,cursor="hand2",command=self.face_data)
        b1.place(x=500,y=100,width=220,height=220)
        
        
        b1=Button(bg_img,text="Face detector",cursor="hand2",command=self.face_data,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1.place(x=500,y=300,width=220,height=40)
        
        
#================= ATTENDANCE BUTTON ========================== 
        img6=Image.open(r"images/image5.png")
        img6=img6.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg6=ImageTk.PhotoImage(img6)
        
        b1=Button(bg_img,image=self.photoimg6,cursor="hand2",command=self.Attendance_data)
        b1.place(x=800,y=100,width=220,height=220)
        
        
        b1=Button(bg_img,text="Attendance",cursor="hand2",command=self.Attendance_data,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1.place(x=800,y=300,width=220,height=40)
        
        
#====================== HELP BUTTON ==============================
        img7=Image.open(r"images/image6.jpg")
        img7=img7.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg7=ImageTk.PhotoImage(img7)
        
        b1=Button(bg_img,image=self.photoimg7,cursor="hand2")
        b1.place(x=1100,y=100,width=220,height=220)
        
        
        b1=Button(bg_img,text="Help",cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1.place(x=1100,y=300,width=220,height=40)
        
        
#================= TRAIN BUTTON =========================== 
        img8=Image.open(r"images/image7.webp")
        img8=img8.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg8=ImageTk.PhotoImage(img8)
        
        b1=Button(bg_img,image=self.photoimg8,cursor="hand2")
        b1.place(x=200,y=380,width=220,height=220)
        
        
        b1=Button(bg_img,text="Train",cursor="hand2",command=self.train_data,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1.place(x=200,y=580,width=220,height=40)
        
        
#====================== PHOTOS BUTTON ============================== 
        img9=Image.open(r"images/image8.webp")
        img9=img9.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg9=ImageTk.PhotoImage(img9)
        
        b1=Button(bg_img,image=self.photoimg9,cursor="hand2",command=self.open_img)
        b1.place(x=500,y=380,width=220,height=220)
        
        
        b1=Button(bg_img,text="Photos",cursor="hand2",command=self.open_img,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1.place(x=500,y=580,width=220,height=40)
        
#===================== Developer BUTTON ===================== 
        img10=Image.open(r"images/image9.webp")
        img10=img10.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg10=ImageTk.PhotoImage(img10)
        
        b1=Button(bg_img,image=self.photoimg10,cursor="hand2")
        b1.place(x=800,y=380,width=220,height=220)
        
        
        b1=Button(bg_img,text="Developer",cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1.place(x=800,y=580,width=220,height=40)
        
#===================== Exit BUTTON =========================== 
        img11=Image.open(r"images/image10.jpg")
        img11=img11.resize((220,220),Image.Resampling.LANCZOS)
        self.photoimg11=ImageTk.PhotoImage(img11)
        
        b1=Button(bg_img,image=self.photoimg11,cursor="hand2")
        b1.place(x=1100,y=380,width=220,height=220)
        
        
        b1=Button(bg_img,text="Developer",cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1.place(x=1100,y=580,width=220,height=40)
        
    def open_img(self):
            os.startfile("data")    
            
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
            
if __name__ == "__main__":
    main()
        