from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os 
import csv 
from tkinter import filedialog

mydata=[]
class Attendance:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1500x750+0+0")
        self.root.title("face Recognition System")
        
#=======VARIABLE=========

        self.var_atten_id=StringVar()
        self.var_atten_roll=StringVar()
        self.var_atten_name=StringVar()
        self.var_atten_dep=StringVar()
        self.var_atten_time=StringVar()
        self.var_atten_date=StringVar()
        self.var_atten_attendance=StringVar()
    
        
#======FIRST IMAGE=======
        img=Image.open(r"images/image.webp")
        img = img.resize((800, 200),Image.Resampling.LANCZOS)

        self.photoimg=ImageTk.PhotoImage(img)
        
        f_lbl=Label(self.root,image=self.photoimg)
        f_lbl.place(x=0,y=0,width=800,height=200)
        
#=======SECOND IMAGE======
        img1=Image.open(r"images/image1.webp")
        img1=img1.resize((800,200),Image.Resampling.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)
        
        f_lbl=Label(self.root,image=self.photoimg1)
        f_lbl.place(x=800,y=0,width=800,height=200)
    
#====BACKGROUND IMAGE=====
        img3=Image.open(r"images/background.jpg")
        img3=img3.resize((1550,1050),Image.Resampling.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)
        
        bg_img=Label(self.root,image=self.photoimg3)
        bg_img.place(x=0,y=200,width=1530,height=710)
        
        title_lbl=Label(bg_img,text="ATTENDANCE MANAGEMENT SYSTEM",font=("times new roman",35,"bold"),bg="white",fg="darkgreen")
        title_lbl.place(x=0,y=0,width=1530,height=45)
    
        main_frame=Frame(bg_img,bd=2,bg="white")
        main_frame.place(x=10,y=55,width=1500,height=600)
    
#====left label frame======

        Left_frame=LabelFrame(main_frame,bd=2,bg="white", relief=RIDGE, text="ATTENDANCE DETAIL",font=("times new roman",12,"bold"))
        Left_frame.place(x=10,y=10,width=760,height=580)
    
# =============left image=================
       
       
        img_left=Image.open(r"images/image2.jpg")
        img_left=img_left.resize((760,130),Image.Resampling.HAMMING)
        self.photoimg_left=ImageTk.PhotoImage(img_left)
    
        f_lbl=Label(Left_frame,image=self.photoimg_left)
        f_lbl.place(x=5,y=0,width=760,height=130)
        
        left_inside_frame=Frame(Left_frame,bd=2,relief=RIDGE,bg="white")
        left_inside_frame.place(x=0,y=135,width=750,height=370)
       
#===================LABELAND ENTRY===================
       
#============ATTENDANCE ID==========
        Attendanceid_label=Label(left_inside_frame,text="ATTENDANCE ID:",font=("times new roman",13,"bold"),bg="white")
        Attendanceid_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)
        
        AttendanceID_entry=ttk.Entry(left_inside_frame,width=20,textvariable=self.var_atten_id,font="comicsansns 11 bold")
        AttendanceID_entry.grid(row=0,column=1,padx=10,pady=5,sticky=W)
       
#==============ROLL NO===========
        roll_label=Label(left_inside_frame,text="Roll:",font="comicsansns 11 bold",bg="white")
        roll_label.grid(row=0,column=2,padx=4,pady=8)
        
        atten_roll=ttk.Entry(left_inside_frame,width=20,textvariable=self.var_atten_roll,font="comicsansns 11 bold")
        atten_roll.grid(row=0,column=3,pady=8)
       
#==============NAME=============
        name_label=Label(left_inside_frame,text="Name:",font="comicsansns 11 bold",bg="white")
        name_label.grid(row=1,column=0)
        
        atten_name=ttk.Entry(left_inside_frame,width=20,textvariable=self.var_atten_name,font="comicsansns 11 bold")
        atten_name.grid(row=1,column=1,pady=8)
       
#=============DEPARTMENT===========
        deplabel=Label(left_inside_frame,text="Department:",font="comicsansns 11 bold",bg="white")
        deplabel.grid(row=1,column=2)
        
        atten_dep=ttk.Entry(left_inside_frame,width=20,textvariable=self.var_atten_dep,font="comicsansns 11 bold")
        atten_dep.grid(row=1,column=3,pady=8)
       
#==============TIME=============
        timelabel=Label(left_inside_frame,text="Time:",font="comicsansns 11 bold",bg="white")
        timelabel.grid(row=2,column=0)
        
        atten_time=ttk.Entry(left_inside_frame,width=20,textvariable=self.var_atten_time,font="comicsansns 11 bold")
        atten_time.grid(row=2,column=1,pady=8)
       
#==============DATE================
        datelabel=Label(left_inside_frame,text="Date:",font="comicsansns 11 bold",bg="white")
        datelabel.grid(row=2,column=2)
        
        atten_date=ttk.Entry(left_inside_frame,width=22,textvariable=self.var_atten_date,font="comicsansns 11 bold")
        atten_date.grid(row=2,column=3,pady=8)
       
#===============ATTENDANCE============
        attendancelabel=Label(left_inside_frame,text="ATTENDANCE Status:",font="comicsansns 11 bold",bg="white")
        attendancelabel.grid(row=3,column=0)
        
        self.atten_status=ttk.Combobox(left_inside_frame,width=20,textvariable=self.var_atten_attendance,font="comicsansns 11 bold",state="readonly")
        self.atten_status["values"]=("Status","present","Absent")
        self.atten_status.current(0)
        self.atten_status.grid(row=3,column=1,pady=8)
       
#=========button frame==========
        btn_frame=Frame(left_inside_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=0,y=300,width=715,height=35)
    
#=======IMPORT CSV BUTTON=======
        save_btn=Button(btn_frame,text="Import csv",command=self.importCsv,width=40,font=("times new roman",12,"bold"),bg="blue",fg="white")
        save_btn.grid(row=0,column=0)
    
# #===EXPORT CSV BUTTON======
#         update_btn=Button(btn_frame,text="Export csv",command=self.exportCsv,width=28,font=("times new roman",12,"bold"),bg="blue",fg="white")
#         update_btn.grid(row=0,column=1)
    

#=========resset buetton==
        reset_btn=Button(btn_frame,text="Reset",command=self.reset_data,width=40,font=("times new roman",12,"bold"),bg="blue",fg="white")
        reset_btn.grid(row=0,column=3)
       
#===============RIGHT LABEL FRAME========================
        
        Right_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="STUDENT HISTORY",font=("times new roman",12,"bold"))
        Right_frame.place(x=780,y=10,width=700,height=580)
    
        tabel_frame=Frame(Right_frame,bd=2,relief=RIDGE,bg="white")
        tabel_frame.place(x=5,y=5,width=700,height=455)
    
#===============SCROLL BARR=================
       
        scroll_x=ttk.Scrollbar(tabel_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(tabel_frame,orient=VERTICAL)
        
        self.AttendanceReportTable=ttk.Treeview(tabel_frame,column=("id","roll","name","department","time","date","attendance"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        
        scroll_x.config(command=self.AttendanceReportTable.xview)
        scroll_y.config(command=self.AttendanceReportTable.yview)
        
        self.AttendanceReportTable.heading("id",text="Attendance ID")
        self.AttendanceReportTable.heading("roll",text="Roll")
        self.AttendanceReportTable.heading("name",text="Name")
        self.AttendanceReportTable.heading("department",text="Department")
        self.AttendanceReportTable.heading("time",text="Time")
        self.AttendanceReportTable.heading("date",text="Date")
        self.AttendanceReportTable.heading("attendance",text="Attendance")
        
        self.AttendanceReportTable["show"]="headings"
        self.AttendanceReportTable.column("id",width=100)
        self.AttendanceReportTable.column("roll",width=100)
        self.AttendanceReportTable.column("name",width=100)
        self.AttendanceReportTable.column("department",width=100)
        self.AttendanceReportTable.column("time",width=100)
        self.AttendanceReportTable.column("date",width=100)
        self.AttendanceReportTable.column("attendance",width=100)
       
        self.AttendanceReportTable.pack(fill=BOTH,expand=1)
        
        self.AttendanceReportTable.bind("<ButtonRelease>",self.get_cursor)

   
#=======================FETCH DATA============================
   
    def fetchData(self,rows):
        self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
        for i in rows:
            self.AttendanceReportTable.insert("",END,values=i)
            
#=====IMPORT DATA======
    def importCsv(self):
        global mydata
        mydata.clear()
        fln=filedialog.askopenfilename(initialdir=os.getcwd(),title="Open CSV",filetypes=(("CSV File","*.csv"),("ALL File","*.*")),parent=self.root)        
        with open(fln) as myfile:
            csvread=csv.reader(myfile,delimiter=",")
            for i in csvread:
             mydata.append(i)
            self.fetchData(mydata)
        
#=====================EXPORT DATA==========================
    
    def exportCsv(self):
        try:
            if len(mydata)<1:
                messagebox.showerror("No Data","No Data Found To Export",parent=self.root)
                return False
            fln=filedialog.asksaveasfile(initialdir=os.getcwd(),title="Open CSV",filetypes=(("CSV File","*.csv"),("ALL File","*.*")),parent=self.root)        
            with open(fln,mode="w",newline="") as myfile:
                exp_write=csv.writer(myfile,delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Export","Your Data Exported To"+os.path.basename(fln)+"successfully")
        except Exception as es:
                messagebox.showerror("Error",f"Due To :{str(es)}",parent=self.root)
    
    def get_cursor(self,event=""):
        cursor_row=self.AttendanceReportTable.focus()
        content=self.AttendanceReportTable.item(cursor_row)
        rows=content['values']
        self.var_atten_id.set(rows[0]) 
        self.var_atten_roll.set(rows[1]) 
        self.var_atten_name.set(rows[2]) 
        self.var_atten_dep.set(rows[3]) 
        self.var_atten_time.set(rows[4]) 
        self.var_atten_date.set(rows[5])    
        self.var_atten_attendance.set(rows[6])         
        
    def reset_data(self):
        self.var_atten_id.set("")
        self.var_atten_roll.set("") 
        self.var_atten_name.set("") 
        self.var_atten_dep.set("")
        self.var_atten_time.set("")
        self.var_atten_date.set("")   
        self.var_atten_attendance.set("")     
           
#     def reset_data(self):  
        
        
        
        
        
        
        
if __name__ == "__main__":
       root=Tk()
       obj=Attendance(root)
       root.mainloop()   
        
        