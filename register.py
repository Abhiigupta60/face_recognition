from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector

class Register:
    def __init__(self,root):
        self.root=root
        self.root.title("Register")
        self.root.geometry("1600x900+0+0")
        
#=================Variable=================

        self.var_fname=StringVar()  
        self.var_lname=StringVar()  
        self.var_contact=StringVar()  
        self.var_email=StringVar()  
        self.var_securityQ=StringVar()  
        self.var_securityA=StringVar()  
        self.var_pass=StringVar()  
        self.var_confpass=StringVar()  
      
      
        bg_img = Image.open(r"C:\Users\lenovo\OneDrive\Desktop\aman project\face_recognition_system\images\image24.jpg")
        bg_img = bg_img.resize((1530, 790), Image.LANCZOS)
        self.bg = ImageTk.PhotoImage(bg_img)

        # Set the background label
        bg_lbl = Label(self.root, image=self.bg)
        bg_lbl.place(x=0, y=0, relwidth=1, relheight=1)
        
#================MAIN FRAME================= 
        frame=Frame(self.root,bg="white")
        frame.place(x=520,y=100,width=800,height=550)
        
#=============REGISTER================    
        register_lbl=Label(frame,text="Register Here",font=("time new roman",20,"bold"),fg="darkgreen",bg="white")      
        register_lbl.place(x=20,y=20)
        
#============LABEL ANS ENTRY============ 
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
        
#............ROW 3...............

        security_Q=Label(frame,text="Select Security Question",font=("time new roman",15,"bold"),bg="white",fg="black")
        security_Q.place(x=50,y=240)
        
        self.combo_security_Q=ttk.Combobox(frame,textvariable=self.var_securityQ,font=("times new roman",15,"bold"),state="readonly")
        self.combo_security_Q["value"] = ("Select","Your name","Your pet name","Your top")
        self.combo_security_Q.place(x=50,y=270,width=250)
        self.combo_security_Q.current(0)
        
        
        security_A=Label(frame,text="security Answer",font=("times new roman",15,"bold"),bg="white",fg="black")
        security_A.place(x=370,y=240)
        
        
        self.text_security=ttk.Entry(frame,textvariable=self.var_securityA,font=("times new roman",15))
        self.text_security.place(x=370,y=270,width=250)
        
#...............ROW 4..................

        paswd=Label(frame,text="Password",font=("time new roman",15,"bold"),bg="white",fg="black") 
        paswd.place(x=50,y=310)

        self.txt_paswd=ttk.Entry(frame,textvariable=self.var_pass,font=("time new roman",15))
        self.txt_paswd.place(x=50,y=340,width=250)
        
        confirm_pswd=Label(frame,text="Confirm Password",font=("time new roman",15,"bold"),bg="white",fg="black") 
        confirm_pswd.place(x=370,y=310)

        self.txt_confirm_pswd=ttk.Entry(frame,textvariable=self.var_confpass,font=("time new roman",15))
        self.txt_confirm_pswd.place(x=370,y=340,width=250)
        
#==============CHECK BUTTON=====================
        self.var_check=IntVar()
        checkbtn=Checkbutton(frame,variable=self.var_check,text="I Agree The Term And Condition",font=("times new roman",12,"bold"),onvalue=1,offvalue=0)
        checkbtn.place(x=50,y=380)
        
#===============Button========================
 
        img=Image.open(r"C:\Users\lenovo\OneDrive\Desktop\aman project\face_recognition_system\images\image16.jpg")
        img=img.resize((200,50),Image.Resampling.LANCZOS)
        self.photoimage=ImageTk.PhotoImage(img)
        b1=Button(frame,image=self.photoimage,command=self.register_dat,borderwidth=0,cursor="hand2",font=("times new roman",15,"bold"))
        b1.place(x=10,y=420,width=200)

        
        # img1=Image.open(r"C:\Users\lenovo\OneDrive\Desktop\aman project\face_recognition_system\images\image17.jpg")
        # img1=img1.resize((200,50),Image.Resampling.LANCZOS)
        # self.photoimage1=ImageTk.PhotoImage(img1)
        # b1=Button(frame,image=self.photoimage1,borderwidth=0,cursor="hand2",command=self.login_data,font=("times new roman",15,"bold"))
        # b1.place(x=330,y=420,width=200)
        
#=============Function Declaration==============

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
                        
                        
if __name__ == "__main__":
    root=Tk()
    app=Register(root)
    root.mainloop()