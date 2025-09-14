import sqlite3
from tkinter import messagebox
from tkinter import *
from tkinter import ttk #Treeview
import os
from tkinter.ttk import Progressbar
import ctypes as ct 
import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def createconnection() :
    global conn,cursor
    conn = sqlite3.connect('Project_db_1650706110.db')
    cursor = conn.cursor()

def mainwindow() :
    root = Tk()
    root.update() 
    w = 850
    h = 600
    x = root.winfo_screenwidth()/2 - w/2
    y = root.winfo_screenheight()/2 - h/2
    root.geometry("%dx%d+%d+%d"%(w,h,x,y))
    root.config(bg='#000000')
    root.resizable(False,False)
    root.title(f'Project - Zeppelin Cafe')
    root.option_add('*font',"Garamond 24 bold")
    root.rowconfigure(0, weight=0)
    root.rowconfigure(1, weight=2)
    root.rowconfigure(2, weight=0)
    root.rowconfigure(3, weight=3)
    root.columnconfigure(0, weight=0)
    root.columnconfigure(1, weight=2)
    root.columnconfigure(2, weight=1)

    DARK_MODE = 20 
    set_windows_attribute = ct.windll.dwmapi.DwmSetWindowAttribute 
    get_parent = ct.windll.user32.GetParent 
    hwnd = get_parent(root.winfo_id()) 
    value = 2 
    value = ct.c_int(value) 
    renduring_policy = DARK_MODE 
    set_windows_attribute(hwnd, renduring_policy, ct.byref(value), ct.sizeof(value))

    return root

def createframe() :
    global top, left, right, bottom, l1, r2, userentry, pwdentry

    global fake_progress, fake_progress_label, eyeButton

    #ข้างบน
    top = Frame(root, bg='#000000')
    top.rowconfigure(0, weight=1)
    top.columnconfigure(0, weight=1)
    top.grid(row=0, columnspan=3, sticky='news')
    #ข้างซ้าย
    left = Frame(root, bg="#000000")   
    left.rowconfigure(0, weight=1)
    left.columnconfigure(0, weight=1)
    left.grid(row=1, columnspan=4, sticky='news')
    #ข้างขวา
    right = Frame(root, bg="#000000")     
    right.rowconfigure(0, weight=1)
    right.columnconfigure(0, weight=1)
    right.grid(row=1, rowspan=3, column=2, sticky='news')
    #ข้างล่าง
    bottom = Frame(root,bg='#000000')
    bottom.rowconfigure(0, weight=1)     
    bottom.columnconfigure(0, weight=1)
    bottom.grid(row=3, columnspan=2, sticky='news')



    l1 = Label(left, bg="#ffffff", width=32, height=8)
    l1.rowconfigure((0,1,2,3), weight=1)
    l1.columnconfigure(0, weight=1)
    l1.grid(row=0, column=0, ipady=10, padx=10, sticky=W)

    r2 = Label(right, bg="#0D0D0D", width=10, height=10)
    r2.rowconfigure((0,1,2,3,4), weight=1)    
    r2.columnconfigure((0,1), weight=1)
    r2.grid(row=0, column=1, ipady=50, padx=10, sticky=E) #177
    # TOP
    logo = Label(top, image=img1, bg="#000000")
    logo.grid(row=0, column=0, padx=30, pady=20, sticky=W)
    
    name = Label(top, image=img3, bg="#000000")
    name.grid(row=0, columnspan=1, pady=20, padx=30)

    Label(image=img27, background="#000000").place(x=9, y=480)
    main_frame = Frame(l1)
    main_frame.pack(fill=BOTH, expand=1)
    my_canvas = Canvas(main_frame, width=380)
    my_canvas.grid(row=0, column=0, columnspan=2, sticky="nsew")
    
    my_scrollbar = ttk.Scrollbar(main_frame, orient=VERTICAL, command=my_canvas.yview)
    my_scrollbar.grid(row=0, column=2, ipadx=115, padx=110, sticky="news")
    my_canvas.configure(yscrollcommand=my_scrollbar.set)
    my_canvas.bind('<Configure>', lambda e: my_canvas.configure(scrollregion=my_canvas.bbox("all")))
    second_frame = Frame(my_canvas, width=400)
    second_frame.columnconfigure(0, weight=1)
    my_canvas.create_window((0,0), window=second_frame, anchor="nw")
    menu_list = ['News : The "HELP" system will be turned off..', 'News : New menu coming soon', 'Code : Z45PGB', 'Code : 60A1R2',
                'Code : F0P4JR ', 'Updates : A new, more elegant UI', 'Updates : Add a user name system', 'Updates : New fruit menu']
    for i, menu in enumerate(menu_list):
        if i < 10:
            Button(second_frame, text=menu, bd=0,font=("Microsoft YaHei UI Light", 10, "bold")).grid(row=i, column=0, pady=8, padx=10, sticky=W)



    login = Button(r2, image=img2, bd=0, bg="#0E0E0E", activebackground="#0E0E0E",command=loadinglogin)
    login.grid(row=4, column=0, pady=20, sticky=S)

    fake_progress_label = Label(bottom, text="Loading...", font=("Microsoft YaHei UI Light", 11, "bold"), fg='#FFFFFF', bg="#000000")
    fake_progress_label.grid(row=0, column=1, padx=10, sticky=N )


    # กำหนดสี
    fake_progress = ttk.Style()
    #fake_progress. theme_use('clam')
    fake_progress. configure("red.Horizontal.TProgressbar", background="#FFD025")

    # หลอด ดาวโหลด
    fake_progress = Progressbar(bottom, orient=HORIZONTAL, length=400, mode='determinate', style="red.Horizontal.TProgressbar")
    fake_progress.grid(row=0, column=1, padx=10, ipadx=118, sticky=W )


    # RIGHT
    singup = Button(r2, image=img4, bd=0, bg="#0E0E0E", activebackground="#0E0E0E", command=singupclick)
    singup.grid(row=0, column=0, pady=20, sticky=N)

    Label(r2, image=img5, bg="#0E0E0E").grid(row=0, column=0, sticky=S)
    
    userentry = Entry(r2, width=20, fg="#D2D2D2", bd=0, bg="#0E0E0E", font=("Microsoft YaHei UI Light", 11, "bold"), textvariable=userinfo)

    userentry.get()
    userentry.delete(0, END)
    userentry.insert(0, "Username")
    
    userentry.bind('<FocusIn>', on_entry_click)
    userentry.bind('<FocusOut>', on_focusout)
    userentry.grid(row=2, column=0,)
    userentry.config(insertbackground="#FFFFFF")
    Frame(r2,width=190,height=2,bg="#A5A5A5").place(y=160)

    pwdentry = Entry(r2, width=20, fg="#D2D2D2", bd=0, bg="#0E0E0E", font=("Microsoft YaHei UI Light", 11, "bold"), textvariable=pwdinfo)

    pwdentry.get()
    pwdentry.delete(0, END)
    pwdentry.insert(0, "Password")
    
    pwdentry.bind('<FocusIn>', on_entry_click2)
    pwdentry.bind('<FocusOut>', on_focusout2)
    pwdentry.grid(row=3, column=0,)
    pwdentry.config(insertbackground="#FFFFFF")
    Frame(r2,width=190,height=2,bg="#A5A5A5").place(y=202)
    

def on_entry_click(event):
    if userentry.get() == "Username":
       userentry.delete(0, "end")
       userentry.insert(0, '')
       userentry.config(fg = '#D2D2D2')
    
def on_focusout(event):
    if userentry.get() == "":
        userentry.insert(0, "Username")
        userentry.config(fg = '#D2D2D2')

def on_entry_click2(event):
    if pwdentry.get() == "Password":
       pwdentry.delete(0, "end")
       pwdentry.insert(0, '')
       pwdentry.config(fg = '#D2D2D2', show="*")

def on_focusout2(event):
    if pwdentry.get() == "":
        pwdentry.insert(0, "Password")
        pwdentry.config(fg = '#D2D2D2', show="")

def loadinglogin() :
        global progress_label, progress
        # Loading
        progress_label = Label(bottom, text="Loading...", font=("Microsoft YaHei UI Light", 11, "bold"), fg='#FFFFFF', bg="#000000")
        progress_label.grid(row=0, column=1, padx=10, sticky=N )

        # กำหนดสี
        progress = ttk.Style()
        #progress. theme_use('clam')
        progress. configure("red.Horizontal.TProgressbar", background="#FFD025")

        # หลอด ดาวโหลด
        progress = Progressbar(bottom, orient=HORIZONTAL, length=400, mode='determinate', style="red.Horizontal.TProgressbar")
        progress.grid(row=0, column=1, padx=5, ipadx=118, sticky=W )
        load()


        
i = 0

def load():
    global i
    if i <= 10:
        txt = 'Loading...' + (str(10*i)+"%")
        progress_label.config(text=txt)
        progress_label.after(600, load)
        progress['value'] = 10*i
        i += 1
    else:
        loginclick()
        

def loginclick() :
    
    global user_result
    
    user = userinfo.get()
    pwd = pwdinfo.get()
    if user == "" :
        messagebox.showwarning("Admin:","Please enter Username")  
        userentry.focus_force()
    else :
        sql = "select * from Login where user=?"
        cursor.execute(sql,[user])
        result = cursor.fetchall()
        if result :
            if pwd == "" :
                messagebox.showwarning("Admin:","Please enter password")
                pwdentry.focus_force()
            else :
                sql = "select * from Login where user=? and pwd=? " 
                cursor.execute(sql,[user,pwd])                      
                user_result = cursor.fetchone()
                if user_result :
                    messagebox.showinfo("Admin:","Login Successfully") 
                    
                    bghome()                                                                                                
                else :                                                                                 
                    messagebox.showwarning("Admin:","Incorrect Username or Password") 
                    pwdentry.select_range(0,END)
                    pwdentry.focus_force() 
                    
        else :
            messagebox.showerror("Admin :","Username not found\n Please register before Login")
            userentry.select_range(0,END)
            userentry.focus_force()

            conn.commit()
            
#----------------------- load -------------------------#
def singupclick():
    global email, userentry1, pwdentry1, cfpwdentry1
    sungup = Frame(root, bg="#000000")
    sungup.rowconfigure(0, weight=0)
    sungup.columnconfigure(0,weight=0)
    sungup.grid(row=0, column=0, rowspan=4, columnspan=4, sticky='news')

    sungup_frame2 = Label(sungup, image=img28, bg="#000000")
    sungup_frame2.pack()


    #

    Button(sungup_frame2, image=img4, bg="#000000", bd=0 ,activebackground="#000000", command=registration).place(x=525, y=420)

    #

    Button(sungup_frame2, image=img29, bg="#000000", bd=0 ,activebackground="#000000", command=createframe).place(x=635, y=490)

    email = Entry(sungup_frame2, width=32, fg="#D2D2D2", bd=0, bg="#000000", font=("Microsoft YaHei UI Light", 10, "bold"))
    email.get()
    email.delete(0, END)
    email.insert(0, "Email Address")
    email.bind('<FocusIn>', on_entry_click_1)
    email.bind('<FocusOut>', on_focusout_1)
    email.place(x=480, y=225)
    email.config(insertbackground="#FFFFFF")
    Frame(sungup_frame2,width=260,height=2,bg="#A5A5A5").place(x=480, y=250)

    userentry1 = Entry(sungup_frame2, width=32, fg="#D2D2D2", bd=0, bg="#000000", font=("Microsoft YaHei UI Light", 10, "bold"))
    userentry1.get()
    userentry1.delete(0, END)
    userentry1.insert(0, "Username")
    userentry1.bind('<FocusIn>', on_entry_click_2)
    userentry1.bind('<FocusOut>', on_focusout_2)
    userentry1.place(x=480, y=275)
    userentry1.config(insertbackground="#FFFFFF")
    Frame(sungup_frame2,width=260,height=2,bg="#A5A5A5").place(x=480, y=300)


    pwdentry1 = Entry(sungup_frame2, width=32, fg="#D2D2D2", bd=0, bg="#000000", font=("Microsoft YaHei UI Light", 10, "bold"))
    pwdentry1.get()
    pwdentry1.delete(0, END)
    pwdentry1.insert(0, "Password")
    pwdentry1.bind('<FocusIn>', on_entry_click_3)
    pwdentry1.bind('<FocusOut>', on_focusout_3)
    pwdentry1.place(x=480, y=325)
    pwdentry1.config(insertbackground="#FFFFFF")
    Frame(sungup_frame2,width=260,height=2,bg="#A5A5A5").place(x=480, y=350)

    cfpwdentry1 = Entry(sungup_frame2, width=32, fg="#D2D2D2", bd=0, bg="#000000", font=("Microsoft YaHei UI Light", 10, "bold"))
    cfpwdentry1.get()
    cfpwdentry1.delete(0, END)
    cfpwdentry1.insert(0, "Confirm Password")
    cfpwdentry1.bind('<FocusIn>', on_entry_click_4)
    cfpwdentry1.bind('<FocusOut>', on_focusout_4)
    cfpwdentry1.place(x=480, y=375)
    cfpwdentry1.config(insertbackground="#FFFFFF")
    Frame(sungup_frame2,width=260,height=2,bg="#A5A5A5").place(x=480, y=400)

#----------------- Email ------------------#
def on_entry_click_1(event):
    if email.get() == "Email Address":
       email.delete(0, "end")
       email.insert(0, '')
       email.config(fg = '#D2D2D2')
    
def on_focusout_1(event):
    if email.get() == "":
        email.insert(0, "Email Address")
        email.config(fg = '#D2D2D2')

#----------------- username ------------------#
def on_entry_click_2(event):
    if userentry1.get() == "Username":
       userentry1.delete(0, "end")
       userentry1.insert(0, '')
       userentry1.config(fg = '#D2D2D2')
    
def on_focusout_2(event):
    if userentry1.get() == "":
        userentry1.insert(0, "Username")
        userentry1.config(fg = '#D2D2D2')

#----------------- Password ------------------#
def on_entry_click_3(event):
    if pwdentry1.get() == "Password":
       pwdentry1.delete(0, "end")
       pwdentry1.insert(0, '')
       pwdentry1.config(fg = '#D2D2D2', show="*")

def on_focusout_3(event):
    if pwdentry1.get() == "":
        pwdentry1.insert(0, "Password")
        pwdentry1.config(fg = '#D2D2D2', show="")

#-------------- Confirm Password ------------------#
def on_entry_click_4(event):
    if cfpwdentry1.get() == "Confirm Password":
       cfpwdentry1.delete(0, "end")
       cfpwdentry1.insert(0, '')
       cfpwdentry1.config(fg = '#D2D2D2', show="*")

def on_focusout_4(event):
    if cfpwdentry1.get() == "":
        cfpwdentry1.insert(0, "Confirm Password")
        cfpwdentry1.config(fg = '#D2D2D2', show="")

#-------------------------------------------#    

def registration() :

    if email.get() == '':
        messagebox.showwarning("Admin","Please enter Email Address")
        email.focus_force()

    elif userentry1.get() == '':
        messagebox.showwarning("Admin","Please enter Username")
        userentry1.focus_force()

    elif pwdentry1.get() == '':
        messagebox.showwarning("Admin","Please enter new Password")
        pwdentry1.focus_force()

    elif cfpwdentry1.get() == '':
        messagebox.showwarning("Admin","Please enter Comfirm Password")
        cfpwdentry1.focus_force()

    elif pwdentry1.get() != cfpwdentry1.get():
        messagebox.showwarning("Admin","Incorrect confirm password")
        pwdentry1.focus_force()

    else:
        sql = "select * from Login where user=?"
        cursor.execute(sql,[userentry1.get()])
        result = cursor.fetchall()
        if result:
            messagebox.showwarning("Admin","Username is alreay exist\nPlease try again")
            userentry1.select_range(0,END)
            userentry1.focus_force()
        else:
            ins_sql = "INSERT INTO Login VALUES(?,?,?)"
            param = [email.get(),userentry1.get(),pwdentry1.get()]
            cursor.execute(ins_sql,param)
            conn.commit()
            retrivedata()
            messagebox.showinfo("Admin","Resgistration successfully")
            
            
            
def retrivedata() :
    sql = "select * from Login"
    cursor.execute(sql)
    result = cursor.fetchall()
    print("Total row = ",len(result))
    for i,data in enumerate(result) :
        print("Row#",i+1,data)
        createframe()







def bghome():

    w = 1300
    h = 900
    x = root.winfo_screenwidth()/2 - w/2
    y = root.winfo_screenheight()/2 - h/2
    root.geometry("%dx%d+%d+%d"%(w,h,x,y))
    root.config(bg='#000000')

    bghome1 = Frame(root, bg="#000000")
    bghome1.rowconfigure(0, weight  =1)
    bghome1.columnconfigure(0,weight=1)
    bghome1.grid(row=0, column=0, rowspan=4, columnspan=4, sticky='news')
    
    wel = Label(bghome1, image=img20, bg="#000000")
    wel.grid(rowspan=5, columnspan=3)

    Button(wel, image=img21, bg="#000000", bd=0 ,activebackground="#000000",command=menu_h1).place(x=73, y=470)

def click1():
    search = Label(search_frame , image=img16, bg="#0E0E0E")
    search.grid(row=0, columnspan=6, pady=20, sticky=N)

    searchbox = Entry(search_frame  , width=65, bg="#000000", bd=0,fg="#FFFFFF", font=("Microsoft YaHei UI Light", 11, "bold"))
    searchbox.grid(row=0, columnspan=6, pady=29, sticky=N)
    searchbox.config(insertbackground="#FFFFFF")
    Button(search_frame, image=img11, command=toggle_win0, bd=0, bg='#0E0E0E', activebackground='#0E0E0E').place(x=5, y=10)
    search_icon = Button(search_frame   , image=img17, bg="#0E0E0E", bd=0, activebackground='#0E0E0E',command=Searchclick)
    search_icon.place(x=910 ,y=21)

def Searchclick () :

    global search_frame
    search_frame = Frame(root,bg="#0E0E0E")
    search_frame.rowconfigure((0,1,2,3,4,5), weight=1)
    search_frame.columnconfigure((0,1,2,3,4,5), weight=1)
    search_frame.grid(row=1, rowspan=3, columnspan=4, sticky='news')

    
    Button(search_frame , image=img11,  bd=0, bg='#0E0E0E', activebackground='#0E0E0E').place(x=5, y=10)

    click1()
    

    if (searchbox.get()).lower() == "espresso" :
        
        coffee_1 = Label(search_frame  , image=img31, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        coffee_1.grid(row=1, columnspan=6, padx=30)
        coffee_1_name = Label(search_frame  , bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Espresso", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        coffee_1_name.grid(row=2, columnspan=6, sticky=N)
        coffee_1_info = Button(search_frame , image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Espresso", 1, 80))
        coffee_1_info.grid(row=2, columnspan=6, pady=15, sticky=S)
    
    if (searchbox.get()).lower() == "latte" :
        coffee_2 = Label(search_frame   , image=img32, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        coffee_2.grid(row=1, columnspan=6, padx=30)
        coffee_2_name = Label(search_frame  , bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Latte", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        coffee_2_name.grid(row=2, columnspan=6, sticky=N)
        coffee_2_info = Button(search_frame , image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Latte", 1, 80))
        coffee_2_info.grid(row=2, columnspan=6, pady=15, sticky=S)

    if (searchbox.get()).lower() == "cappuccino" :
        coffee_3 = Label(search_frame   , image=img33, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        coffee_3.grid(row=1, columnspan=6, padx=30)
        coffee_3_name = Label(search_frame  , bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="cappuccino", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        coffee_3_name.grid(row=2, columnspan=6, sticky=N)
        coffee_3_info = Button(search_frame , image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Cappuccino", 1, 85))
        coffee_3_info.grid(row=2, columnspan=6, pady=15, sticky=S)

    if (searchbox.get()).lower() == "affogato" :
        coffee_4 = Label(search_frame   , image=img34, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        coffee_4.grid(row=1, columnspan=6, padx=30)
        coffee_4_name = Label(search_frame  , bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="affogato", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        coffee_4_name.grid(row=2, columnspan=6, sticky=N)
        coffee_4_info = Button(search_frame , image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Affogato", 1, 90)) 
        coffee_4_info.grid(row=2, columnspan=6, pady=15, sticky=S)

        
    if (searchbox.get()).lower() == "americano" :
        coffee_5 = Label(search_frame   , image=img35, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        coffee_5.grid(row=1, columnspan=6, padx=30)
        coffee_5_name = Label(search_frame  , bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="americano", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        coffee_5_name.grid(row=2, columnspan=6, sticky=N)
        coffee_5_info = Button(search_frame , image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Americano", 1, 80))
        coffee_5_info.grid(row=2, columnspan=6, pady=15, sticky=S)

    if (searchbox.get()).lower() == "mocha" :
        coffee_6 = Label(search_frame   , image=img36, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        coffee_6.grid(row=1, columnspan=6, padx=30)
        coffee_6_name = Label(search_frame  , bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="mocha", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        coffee_6_name.grid(row=2, columnspan=6, sticky=N)
        coffee_6_info = Button(search_frame , image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Mocha", 1, 85))
        coffee_6_info.grid(row=2, columnspan=6, pady=15, sticky=S)

    if (searchbox.get()).lower() == "match espresso" :
        coffee_7 = Label(search_frame   , image=img37, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        coffee_7.grid(row=1, columnspan=6, padx=30)
        coffee_7_name = Label(search_frame  , bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="match espresso", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        coffee_7_name.grid(row=2, columnspan=6, sticky=N)
        coffee_7_info = Button(search_frame , image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Matcha Espresso", 1, 100))
        coffee_7_info.grid(row=2, columnspan=6, pady=15, sticky=S)

    if (searchbox.get()).lower() == "daigona coffee" :
        coffee_8 = Label(search_frame   , image=img38, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        coffee_8.grid(row=1, columnspan=6, padx=30)
        coffee_8_name = Label(search_frame  , bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="daigona coffee", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        coffee_8_name.grid(row=2, columnspan=6, sticky=N)
        coffee_8_info = Button(search_frame , image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Dalgona Coffee", 1, 90))
        coffee_8_info.grid(row=2, columnspan=6, pady=15, sticky=S)
    
    if (searchbox.get()).lower() == "caramel macchiato" :
        coffee_9 = Label(search_frame   , image=39, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        coffee_9.grid(row=1, columnspan=6, padx=30)
        coffee_9_name = Label(search_frame  , bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="caramel macchiato", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        coffee_9_name.grid(row=2, columnspan=6, sticky=N)
        coffee_9_info = Button(search_frame , image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Caramel Macchiato", 1,85))
        coffee_9_info.grid(row=2, columnspan=6, pady=15, sticky=S)

    if (searchbox.get()).lower() == "white choc macchiato" :
        coffee_10 = Label(search_frame   , image=img40, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        coffee_10.grid(row=1, columnspan=6, padx=30)
        coffee_10_name = Label(search_frame  , bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="white choc macchiato", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        coffee_10_name.grid(row=2, columnspan=6, sticky=N)
        coffee_10_info = Button(search_frame , image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("White Choc Macchiato", 1, 100))
        coffee_10_info.grid(row=2, columnspan=6, pady=15, sticky=S)



    if (searchbox.get()).lower() == "matcha latte" :
        tea_1 = Label(search_frame, image=img41, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        tea_1.grid(row=1, columnspan=6, padx=30)
        tea_1_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Matcha Latte", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        tea_1_name.grid(row=2, columnspan=6, sticky=N)
        tea_1_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Matcha Latte", 1, 75))
        tea_1_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "green tea" :
        tea_2 = Label(search_frame, image=img42, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        tea_2.grid(row=1, columnspan=6, padx=30)
        tea_2_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Green Tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        tea_2_name.grid(row=2, columnspan=6, sticky=N)
        tea_2_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Green Tea", 1, 70))
        tea_2_info.grid(row=2, columnspan=6, pady=15, sticky=S)

    if (searchbox.get()).lower() == "thai iced tea" :
        tea_3 = Label(search_frame, image=img43, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        tea_3.grid(row=1, columnspan=6, padx=30)
        tea_3_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Thai Iced Tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        tea_3_name.grid(row=2, columnspan=6, sticky=N)
        tea_3_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Thai Iced Tea", 1, 70))
        tea_3_info.grid(row=2, columnspan=6, pady=15, sticky=S)   
        
    if (searchbox.get()).lower() == "jasmine tea" :
        tea_4 = Label(search_frame, image=img44, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        tea_4.grid(row=1, columnspan=6, padx=30)
        tea_4_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Jasmine Tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        tea_4_name.grid(row=2, columnspan=6, sticky=N)
        tea_4_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Jasmine Tea", 1, 75))
        tea_4_info.grid(row=2, columnspan=6, pady=15, sticky=S)

    if (searchbox.get()).lower() == "gold red tea" :
        tea_5 = Label(search_frame, image=45, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        tea_5.grid(row=1, columnspan=6, padx=30)
        tea_5_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Gold Red Tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        tea_5_name.grid(row=2, columnspan=6, sticky=N)
        tea_5_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Gold Red Tea", 1, 75))
        tea_5_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "peanut butter tea" :
        tea_6 = Label(search_frame, image=img46, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        tea_6.grid(row=1, columnspan=6, padx=30)
        tea_6_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Peanut Butter Tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        tea_6_name.grid(row=2, columnspan=6, sticky=N)
        tea_6_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Peanut Butter Tea", 1, 100))
        tea_6_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "peach tea" :
        tea_7 = Label(search_frame, image=img47, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        tea_7.grid(row=1, columnspan=6, padx=30)
        tea_7_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Peach tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        tea_7_name.grid(row=2, columnspan=6, sticky=N)
        tea_7_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Peach tea", 1, 80))
        tea_7_info.grid(row=2, columnspan=6, pady=15, sticky=S)   
        
    elif (searchbox.get()).lower() == "lemon tea" :
        tea_8 = Label(search_frame, image=img48, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        tea_8.grid(row=1, columnspan=6, padx=30)
        tea_8_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="lemon tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        tea_8_name.grid(row=2, columnspan=6, sticky=N)
        tea_8_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Lemon tea", 1, 70))
        tea_8_info.grid(row=2, columnspan=6, pady=15, sticky=S)

    if (searchbox.get()).lower() == "taiwan tea" :
        tea_9 = Label(search_frame, image=img49, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        tea_9.grid(row=1, columnspan=6, padx=30)
        tea_9_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Taiwan tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        tea_9_name.grid(row=2, columnspan=6, sticky=N)
        tea_9_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Taiwan tea", 1, 70))
        tea_9_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "black tea" :
        tea_10 = Label(search_frame, image=img50, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        tea_10.grid(row=1, columnspan=6, padx=30)
        tea_10_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="black tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        tea_10_name.grid(row=2, columnspan=6, sticky=N)
        tea_10_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Black tea", 1, 75))
        tea_10_info.grid(row=2, columnspan=6, pady=15, sticky=S)  
        
        
        
        
    if (searchbox.get()).lower() == "fleue de cao" :     
        milk_1 = Label(search_frame, image=img51, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        milk_1.grid(row=1, columnspan=6, padx=30)
        milk_1_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Fleue De Cao", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        milk_1_name.grid(row=2, columnspan=6, sticky=N)
        milk_1_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Fleue De Cao", 1, 80))
        milk_1_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "iced chocolate" :     
        milk_2 = Label(search_frame, image=img52, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        milk_2.grid(row=1, columnspan=6, padx=30)
        milk_2_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Iced Chocolate", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        milk_2_name.grid(row=2, columnspan=6, sticky=N)
        milk_2_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Iced Chocolate", 1, 70))
        milk_2_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "cocoa" :     
        milk_3 = Label(search_frame, image=img53, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        milk_3.grid(row=1, columnspan=6, padx=30)
        milk_3_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Cocoa", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        milk_3_name.grid(row=2, columnspan=6, sticky=N)
        milk_3_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Cocoa", 1, 65))
        milk_3_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "dark chocolate" :     
        milk_4 = Label(search_frame, image=img54, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        milk_4.grid(row=1, columnspan=6, padx=30)
        milk_4_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Dark Chocolate", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        milk_4_name.grid(row=2, columnspan=6, sticky=N)
        milk_4_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Dark Chocolate", 1, 75))
        milk_4_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "strawberry milk" :     
        milk_5 = Label(search_frame, image=img55, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        milk_5.grid(row=1, columnspan=6, padx=30)
        milk_5_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Strawberry Milk", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        milk_5_name.grid(row=2, columnspan=6, sticky=N)
        milk_5_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Strawberry Milk", 1, 65))
        milk_5_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "signature chocolate" :     
        milk_6 = Label(search_frame, image=img56, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        milk_6.grid(row=1, columnspan=6, padx=30)
        milk_6_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Signature Chocolate", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        milk_6_name.grid(row=2, columnspan=6, sticky=N)
        milk_6_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Signature Chocolate", 1, 80))
        milk_6_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "green tea" :     
        milk_7 = Label(search_frame, image=img57, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        milk_7.grid(row=1, columnspan=6, padx=30)
        milk_7_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Green Tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        milk_7_name.grid(row=2, columnspan=6, sticky=N)
        milk_7_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Green Tea", 1, 60))
        milk_7_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "pink milk" :     
        milk_8 = Label(search_frame, image=img58, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        milk_8.grid(row=1, columnspan=6, padx=30)
        milk_8_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Pink Milk", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        milk_8_name.grid(row=2, columnspan=6, sticky=N)
        milk_8_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Pink Milk", 1, 60))
        milk_8_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "thai tea" :     
        milk_9 = Label(search_frame, image=img59, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        milk_9.grid(row=1, columnspan=6, padx=30)
        milk_9_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Thai Tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        milk_9_name.grid(row=2, columnspan=6, sticky=N)
        milk_9_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Thai Tea", 1, 60))
        milk_9_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "chocolate frappe" :     
        milk_10 = Label(search_frame, image=img60, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        milk_10.grid(row=1, columnspan=6, padx=30)
        milk_10_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Chocolate Frappe", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        milk_10_name.grid(row=2, columnspan=6, sticky=N)
        milk_10_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Chocolate Frappe", 1, 100))
        milk_10_info.grid(row=2, columnspan=6, pady=15, sticky=S)
    
    
    
    if (searchbox.get()).lower() == "watermelon smoothie" : 
        fruit_1 = Label(search_frame, image=img61, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        fruit_1.grid(row=1, columnspan=6, padx=30)
        fruit_1_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Watermelon Smoothie", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        fruit_1_name.grid(row=2, columnspan=6, sticky=N)
        fruit_1_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Watermelon Smoothie", 1, 60))
        fruit_1_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "lemon juice" : 
        fruit_2 = Label(search_frame, image=img62, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        fruit_2.grid(row=1, columnspan=6, padx=30)
        fruit_2_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Lemon Juice", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        fruit_2_name.grid(row=2, columnspan=6, sticky=N)
        fruit_2_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Lemon Juice", 1, 65))
        fruit_2_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "kiwi juice" : 
        fruit_3 = Label(search_frame, image=img63, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        fruit_3.grid(row=1, columnspan=6, padx=30)
        fruit_3_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Kiwi Juice", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        fruit_3_name.grid(row=2, columnspan=6, sticky=N)
        fruit_3_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Kiwi Juice", 1, 65))
        fruit_3_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "honey passion fruit juice" : 
        fruit_4 = Label(search_frame, image=img64, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        fruit_4.grid(row=1, columnspan=6, padx=30)
        fruit_4_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Honey Passion Fruit Juice", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        fruit_4_name.grid(row=2, columnspan=6, sticky=N)
        fruit_4_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Honey Passion Fruit Jui", 1, 70))
        fruit_4_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "apple juice" : 
        fruit_5 = Label(search_frame, image=img65, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        fruit_5.grid(row=1, columnspan=6, padx=30)
        fruit_5_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Apple Juice", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        fruit_5_name.grid(row=2, columnspan=6, sticky=N)
        fruit_5_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Apple Juice", 1, 60))
        fruit_5_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "Red Grape juice" : 
        fruit_6 = Label(search_frame, image=img66, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        fruit_6.grid(row=1, columnspan=6, padx=30)
        fruit_6_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Red Grape Juice", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        fruit_6_name.grid(row=2, columnspan=6, sticky=N)
        fruit_6_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Red Grape Juice", 1, 70))
        fruit_6_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "orange juice" : 
        fruit_7 = Label(search_frame, image=img67, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        fruit_7.grid(row=1, columnspan=6, padx=30)
        fruit_7_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Orange juice", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        fruit_7_name.grid(row=2, columnspan=6, sticky=N)
        fruit_7_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Orange juice", 1, 60))
        fruit_7_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "berry juice" : 
        fruit_8 = Label(search_frame, image=img68, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        fruit_8.grid(row=1, columnspan=6, padx=30)
        fruit_8_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Berry Juice", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        fruit_8_name.grid(row=2, columnspan=6, sticky=N)
        fruit_8_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Berry Juice", 1, 70))
        fruit_8_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "lychee juice" : 
        fruit_9 = Label(search_frame, image=img69, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        fruit_9.grid(row=1, columnspan=6, padx=30)
        fruit_9_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Lychee juice", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        fruit_9_name.grid(row=2, columnspan=6, sticky=N)
        fruit_9_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Lychee juice", 1, 70))
        fruit_9_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "strawberry yogurt" : 
        fruit_10 = Label(search_frame, image=img70, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        fruit_10.grid(row=1, columnspan=6, padx=30)
        fruit_10_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Strawberry Yogurt", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        fruit_10_name.grid(row=2, columnspan=6, sticky=N)
        fruit_10_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Strawberry Yogurt", 1, 90))
        fruit_10_info.grid(row=2, columnspan=6, pady=15, sticky=S)



    if (searchbox.get()).lower() == "blueberry cheesecake" :
        cake_1 = Label(search_frame, image=img71, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        cake_1.grid(row=1, columnspan=6, padx=30)
        cake_1_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Blueberry Cheesecake", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        cake_1_name.grid(row=2, columnspan=6, sticky=N)
        cake_1_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Blueberry Cheesecake", 1, 140))
        cake_1_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "coconut cake" :
        cake_2 = Label(search_frame, image=img72, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        cake_2.grid(row=1, columnspan=6, padx=30)
        cake_2_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Coconut Cake", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        cake_2_name.grid(row=2, columnspan=6, sticky=N)
        cake_2_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Coconut Cake", 1, 140))
        cake_2_info.grid(row=2, columnspan=6, pady=15, sticky=S)    
        
        
    if (searchbox.get()).lower() == "chocolate cake" :
        cake_3 = Label(search_frame, image=img73, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        cake_3.grid(row=1, columnspan=6, padx=30)
        cake_3_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Chocolate Cake", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        cake_3_name.grid(row=2, columnspan=6, sticky=N)
        cake_3_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Chocolate Cake", 1, 110))
        cake_3_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "egg yolk thread cake" :
        cake_4 = Label(search_frame, image=img74, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        cake_4.grid(row=1, columnspan=6, padx=30)
        cake_4_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Egg Yolk Thread Cake", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        cake_4_name.grid(row=2, columnspan=6, sticky=N)
        cake_4_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Egg Yolk Thread Cake", 1, 110))
        cake_4_info.grid(row=2, columnspan=6, pady=15, sticky=S)    
        
    if (searchbox.get()).lower() == "strawberry cake" :
        cake_5 = Label(search_frame, image=img75, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        cake_5.grid(row=1, columnspan=6, padx=30)
        cake_5_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Strawberry Cake", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        cake_5_name.grid(row=2, columnspan=6, sticky=N)
        cake_5_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Strawberry Cake", 1, 110))
        cake_5_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "jerry cake" :
        cake_6 = Label(search_frame, image=img76, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        cake_6.grid(row=1, columnspan=6, padx=30)
        cake_6_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Jerry Cake", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        cake_6_name.grid(row=2, columnspan=6, sticky=N)
        cake_6_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Jerry Cake", 1, 170))
        cake_6_info.grid(row=2, columnspan=6, pady=15, sticky=S)    
        
        
    if (searchbox.get()).lower() == "crepe cake" :
        cake_7 = Label(search_frame, image=img77, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        cake_7.grid(row=1, columnspan=6, padx=30)
        cake_7_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Crepe Cake", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        cake_7_name.grid(row=2, columnspan=6, sticky=N)
        cake_7_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Crepe Cake", 1, 150))
        cake_7_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "purple cheesecake" :
        cake_8 = Label(search_frame, image=img78, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        cake_8.grid(row=1, columnspan=6, padx=30)
        cake_8_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Purple Cheesecake", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        cake_8_name.grid(row=2, columnspan=6, sticky=N)
        cake_8_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Purple Cheesecake", 1, 160))
        cake_8_info.grid(row=2, columnspan=6, pady=15, sticky=S)    
        
    if (searchbox.get()).lower() == "caramel Cake" :
        cake_9 = Label(search_frame, image=img79, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        cake_9.grid(row=1, columnspan=6, padx=30)
        cake_9_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Caramel Cake", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        cake_9_name.grid(row=2, columnspan=6, sticky=N)
        cake_9_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Caramel Cake", 1, 110))
        cake_9_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "lemon cheesecake" :
        cake_10 = Label(search_frame, image=img80, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        cake_10.grid(row=1, columnspan=6, padx=30)
        cake_10_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Lemon Cheesecake", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        cake_10_name.grid(row=2, columnspan=6, sticky=N)
        cake_10_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Lemon Cheesecake", 1, 120))
        cake_10_info.grid(row=2, columnspan=6, pady=15, sticky=S)    
        
    
        
    if (searchbox.get()).lower() == "sausage roll" :   
        bakery_1 = Label(search_frame, image=img81, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        bakery_1.grid(row=1, columnspan=6, padx=30)
        bakery_1_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Sausage Roll", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        bakery_1_name.grid(row=2, columnspan=6, sticky=N)
        bakery_1_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Sausage Roll", 1, 85))
        bakery_1_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "chocolate cookie" :   
        bakery_2 = Label(search_frame, image=img82, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        bakery_2.grid(row=1, columnspan=6, padx=30)
        bakery_2_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Chocolate Cookie", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        bakery_2_name.grid(row=2, columnspan=6, sticky=N)
        bakery_2_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Chocolate Cookie", 1, 70))
        bakery_2_info.grid(row=2, columnspan=6, pady=15, sticky=S)

    if (searchbox.get()).lower() == "chicken pie" :   
        bakery_3 = Label(search_frame, image=img83, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        bakery_3.grid(row=1, columnspan=6, padx=30)
        bakery_3_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Chicken Pie", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        bakery_3_name.grid(row=2, columnspan=6, sticky=N)
        bakery_3_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Chicken Pie", 1, 90))
        bakery_3_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "donut" :   
        bakery_4 = Label(search_frame, image=img84, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        bakery_4.grid(row=1, columnspan=6, padx=30)
        bakery_4_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Donut", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        bakery_4_name.grid(row=2, columnspan=6, sticky=N)
        bakery_4_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Donut", 1, 70))
        bakery_4_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "chocolate donut" :   
        bakery_5 = Label(search_frame, image=img85, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        bakery_5.grid(row=1, columnspan=6, padx=30)
        bakery_5_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Chocolate Donut", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        bakery_5_name.grid(row=2, columnspan=6, sticky=N)
        bakery_5_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Chocolate Donut", 1, 75))
        bakery_5_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "custard waffle" :   
        bakery_6 = Label(search_frame, image=img86, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        bakery_6.grid(row=1, columnspan=6, padx=30)
        bakery_6_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Custard Waffle", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        bakery_6_name.grid(row=2, columnspan=6, sticky=N)
        bakery_6_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Custard Waffle", 1, 85))
        bakery_6_info.grid(row=2, columnspan=6, pady=15, sticky=S)

    if (searchbox.get()).lower() == "butterfly biscuit" :   
        bakery_7 = Label(search_frame, image=img87, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        bakery_7.grid(row=1, columnspan=6, padx=30)
        bakery_7_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Butterfly Biscuit", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        bakery_7_name.grid(row=2, columnspan=6, sticky=N)
        bakery_7_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Butterfly Biscuit", 1, 100))
        bakery_7_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "almond croissant" :   
        bakery_8 = Label(search_frame, image=img88, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        bakery_8.grid(row=1, columnspan=6, padx=30)
        bakery_8_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Almond Croissant", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        bakery_8_name.grid(row=2, columnspan=6, sticky=N)
        bakery_8_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Almond Croissant", 1, 85))
        bakery_8_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "banana muffin" :   
        bakery_9 = Label(search_frame, image=img89, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        bakery_9.grid(row=1, columnspan=6, padx=30)
        bakery_9_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Banana Muffin", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        bakery_9_name.grid(row=2, columnspan=6, sticky=N)
        bakery_9_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Banana Muffin", 1, 100))
        bakery_9_info.grid(row=2, columnspan=6, pady=15, sticky=S)
        
    if (searchbox.get()).lower() == "pancake" :   
        bakery_10 = Label(search_frame, image=img90, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
        bakery_10.grid(row=1, columnspan=6, padx=30)
        bakery_10_name = Label(search_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Pancake", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
        bakery_10_name.grid(row=2, columnspan=6, sticky=N)
        bakery_10_info = Button(search_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Pancake", 1, 70))
        bakery_10_info.grid(row=2, columnspan=6, pady=15, sticky=S)

def menu_h1():

    global coffee_frame, top3 ,searchbox

    coffee_frame = Frame(root, bg="#0E0E0E")   
    coffee_frame.rowconfigure((0,1,2,3,4,5), weight=1)
    coffee_frame.columnconfigure((0,1,2,3,4,5), weight=1)
    coffee_frame.grid(row=1, rowspan=3, columnspan=4, sticky='news')

    #ข้างบน
    top3 = Frame(root, bg='#000000')  
    top3.rowconfigure(0, weight=1)
    top3.columnconfigure((0,1,2,3,4,5), weight=1)
    top3.grid(row=0, columnspan=4, sticky='news')

    logo3 = Label(top3, image=img6, bg="#000000")
    logo3.grid(row=0, column=0, padx=40, pady=10, sticky=NW)

    zcf3 = Label(top3, image=img5, bg="#000000")
    zcf3.grid(row=0, column=0, padx=30, pady=30, sticky=SW)

    Label(top3, image=img13, bg="#000000").place(y=150)

    home_icon = Button(top3, image=img7, bg="#000000", bd=0, activebackground="#000000", command=bghome)
    home_icon.grid(row=0, column=1, sticky=E)

    menu_icon = Button(top3, image=img8, bg="#000000", bd=0, activebackground="#000000", command=menu_h1)
    menu_icon.grid(row=0, column=2, sticky=E)

    help_icon = Button(top3, image=img12, bg="#000000", bd=0, activebackground="#000000", command=contac)
    help_icon.grid(row=0, column=3, sticky=E)

    basket_icon = Button(top3, image=img9, bg="#000000", bd=0, activebackground="#000000", command=cart)
    basket_icon.grid(row=0, column=4, sticky=E)

    #ชื่อ username

    user_name = Label(top3, text=""+str(user_result[1]), fg="#E5B226", bg="#000000", anchor=W,font=("Microsoft YaHei UI Light", 11, "bold"))
    user_name.grid(row=0, column=5)

    user_icon = Label(top3, image=img10, bg="#000000")
    user_icon.grid(row=0, column=5, padx=30,sticky=E)


    Button(coffee_frame , image=img11, command=toggle_win1, bd=0, bg='#0E0E0E', activebackground='#0E0E0E').place(x=5, y=10)
    
    search = Label(coffee_frame , image=img16, bg="#0E0E0E")
    search.grid(row=0, columnspan=6, pady=20, sticky=N)
    
    searchbox = Entry(coffee_frame  , width=65, bg="#000000", bd=0,fg="#FFFFFF", font=("Microsoft YaHei UI Light", 11, "bold"))
    searchbox.grid(row=0, columnspan=6, pady=29, sticky=N)
    searchbox.config(insertbackground="#FFFFFF")

    search_icon = Button(coffee_frame   , image=img17, bg="#0E0E0E", bd=0, activebackground='#0E0E0E',command=Searchclick)
    search_icon.place(x=910 ,y=21)
    
    coffee_1 = Label(coffee_frame   , image=img31, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    coffee_1.grid(row=1, column=0, padx=30)
    coffee_1_name = Label(coffee_frame  , bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Espresso", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    coffee_1_name.grid(row=2, column=0, sticky=N)
    coffee_1_info = Button(coffee_frame , image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Espresso", 1, 80))
    coffee_1_info.grid(row=2, column=0, pady=15, sticky=S)


    coffee_2 = Label(coffee_frame   , image=img32, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    coffee_2.grid(row=1, column=1, padx=20)
    coffee_2_name = Label(coffee_frame  , bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Latte", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    coffee_2_name.grid(row=2, column=1, sticky=N)
    coffee_2_info = Button(coffee_frame , image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Latte", 1, 80))
    coffee_2_info.grid(row=2, column=1, pady=15, sticky=S)


    coffee_3 = Label(coffee_frame   , image=img33, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    coffee_3.grid(row=1, column=2, padx=20)
    coffee_3_name = Label(coffee_frame  , bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Cappuccino", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    coffee_3_name.grid(row=2, column=2, sticky=N)
    coffee_3_info = Button(coffee_frame , image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Cappuccino", 1, 85))
    coffee_3_info.grid(row=2, column=2, pady=15, sticky=S)


    coffee_4 = Label(coffee_frame   , image=img34, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    coffee_4.grid(row=1, column=3, padx=20)
    coffee_4_name = Label(coffee_frame  , bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Affogato", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    coffee_4_name.grid(row=2, column=3, sticky=N)
    coffee_4_info = Button(coffee_frame , image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Affogato", 1, 90))
    coffee_4_info.grid(row=2, column=3, pady=15, sticky=S)
    

    coffee_5 = Label(coffee_frame   , image=img35, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    coffee_5.grid(row=1, column=4, padx=20)
    coffee_5_name = Label(coffee_frame  , bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Americano", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    coffee_5_name.grid(row=2, column=4, sticky=N)
    coffee_5_info = Button(coffee_frame , image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Americano", 1, 80))
    coffee_5_info.grid(row=2, column=4, pady=15, sticky=S)
    

    coffee_6 = Label(coffee_frame   , image=img36, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    coffee_6.grid(row=3, column=0, padx=30)
    coffee_6_name = Label(coffee_frame  , bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Mocha", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    coffee_6_name.grid(row=4, column=0, sticky=N)
    coffee_6_info = Button(coffee_frame , image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Mocha", 1, 85))
    coffee_6_info.grid(row=4, column=0, pady=15, sticky=S)
    

    coffee_7 = Label(coffee_frame   , image=img37, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    coffee_7.grid(row=3, column=1, padx=20)
    coffee_7_name = Label(coffee_frame  , bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Matcha Espresso", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    coffee_7_name.grid(row=4, column=1, sticky=N)
    coffee_7_info = Button(coffee_frame , image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Matcha Espresso", 1, 100))
    coffee_7_info.grid(row=4, column=1, pady=15, sticky=S)
    

    coffee_8 = Label(coffee_frame   , image=img38, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    coffee_8.grid(row=3, column=2, padx=20)
    coffee_8_name = Label(coffee_frame  , bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Dalgona Coffee", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    coffee_8_name.grid(row=4, column=2, sticky=N)
    coffee_8_info = Button(coffee_frame , image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Dalgona Coffee", 1, 90))
    coffee_8_info.grid(row=4, column=2, pady=15, sticky=S)
    

    coffee_9 = Label(coffee_frame   , image=img39, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    coffee_9.grid(row=3, column=3, padx=20)
    coffee_9_name = Label(coffee_frame  , bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Caramel Macchiato", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    coffee_9_name.grid(row=4, column=3, sticky=N)
    coffee_9_info = Button(coffee_frame , image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Caramel Macchiato", 1, 85))
    coffee_9_info.grid(row=4, column=3, pady=15, sticky=S)
    
    
    coffee_10 = Label(coffee_frame  , image=img40, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    coffee_10.grid(row=3, column=4, padx=20)
    coffee_10_name = Label(coffee_frame , bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="White Choc Macchiato", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    coffee_10_name.grid(row=4, column=4, sticky=N)
    coffee_10_info = Button(coffee_frame    , image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("White Choc Macchiato", 1, 90))
    coffee_10_info.grid(row=4, column=4, pady=15, sticky=S)
  
def tea():

    global tea_frame,searchbox
    
    
    tea_frame = Frame(root, bg="#0E0E0E")   
    tea_frame.rowconfigure((0,1,2,3,4,5), weight=1)
    tea_frame.columnconfigure((0,1,2,3,4,5), weight=1)
    tea_frame.grid(row=1, rowspan=3, columnspan=4, sticky='news')

    Button(tea_frame, image=img11, command=toggle_win2, bd=0, bg='#0E0E0E', activebackground='#0E0E0E').place(x=5, y=10)
    
    search = Label(tea_frame, image=img16, bg="#0E0E0E")
    search.grid(row=0, columnspan=6, pady=20, sticky=N)
    
    searchbox = Entry(tea_frame, width=65, bg="#000000", bd=0,fg="#FFFFFF", font=("Microsoft YaHei UI Light", 11, "bold"))
    searchbox.grid(row=0, columnspan=6, pady=29, sticky=N)
    searchbox.config(insertbackground="#FFFFFF")

    search_icon = Button(tea_frame, image=img17, bg="#0E0E0E", bd=0, activebackground='#0E0E0E',command=Searchclick)
    search_icon.place(x=910 ,y=21)
    
    tea_1 = Label(tea_frame, image=img41, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    tea_1.grid(row=1, column=0, padx=30)
    tea_1_name = Label(tea_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Matcha Latte", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    tea_1_name.grid(row=2, column=0, sticky=N)
    tea_1_info = Button(tea_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Matcha Latte", 1, 75))
    tea_1_info.grid(row=2, column=0, pady=15, sticky=S)


    tea_2 = Label(tea_frame, image=img42, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    tea_2.grid(row=1, column=1, padx=20)
    tea_2_name = Label(tea_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Green Tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    tea_2_name.grid(row=2, column=1, sticky=N)
    tea_2_info = Button(tea_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Green Tea", 1, 70))
    tea_2_info.grid(row=2, column=1, pady=15, sticky=S)


    tea_3 = Label(tea_frame, image=img43, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    tea_3.grid(row=1, column=2, padx=20)
    tea_3_name = Label(tea_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Thai Iced Tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    tea_3_name.grid(row=2, column=2, sticky=N)
    tea_3_info = Button(tea_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Thai Iced Tea", 1, 70))
    tea_3_info.grid(row=2, column=2, pady=15, sticky=S)


    tea_4 = Label(tea_frame, image=img44, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    tea_4.grid(row=1, column=3, padx=20)
    tea_4_name = Label(tea_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Jasmine Tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    tea_4_name.grid(row=2, column=3, sticky=N)
    tea_4_info = Button(tea_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Jasmine Tea", 1, 75))
    tea_4_info.grid(row=2, column=3, pady=15, sticky=S)
    

    tea_5 = Label(tea_frame, image=img45, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    tea_5.grid(row=1, column=4, padx=20)
    tea_5_name = Label(tea_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Gold Red Tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    tea_5_name.grid(row=2, column=4, sticky=N)
    tea_5_info = Button(tea_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Gold Red Tea", 1, 75))
    tea_5_info.grid(row=2, column=4, pady=15, sticky=S)
    

    tea_6 = Label(tea_frame, image=img46, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    tea_6.grid(row=3, column=0, padx=30)
    tea_6_name = Label(tea_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Peanut Butter Tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    tea_6_name.grid(row=4, column=0, sticky=N)
    tea_6_info = Button(tea_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Peanut Butter Tea", 1, 100))
    tea_6_info.grid(row=4, column=0, pady=15, sticky=S)
    

    tea_7 = Label(tea_frame, image=img47, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    tea_7.grid(row=3, column=1, padx=20)
    tea_7_name = Label(tea_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Peach tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    tea_7_name.grid(row=4, column=1, sticky=N)
    tea_7_info = Button(tea_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Peach tea", 1, 80))
    tea_7_info.grid(row=4, column=1, pady=15, sticky=S)
    

    tea_8 = Label(tea_frame, image=img48, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    tea_8.grid(row=3, column=2, padx=20)
    tea_8_name = Label(tea_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Lemon tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    tea_8_name.grid(row=4, column=2, sticky=N)
    tea_8_info = Button(tea_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Lemon tea", 1, 70))
    tea_8_info.grid(row=4, column=2, pady=15, sticky=S)
    

    tea_9 = Label(tea_frame, image=img49, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    tea_9.grid(row=3, column=3, padx=20)
    tea_9_name = Label(tea_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Taiwan tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    tea_9_name.grid(row=4, column=3, sticky=N)
    tea_9_info = Button(tea_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Taiwan tea", 1, 70))
    tea_9_info.grid(row=4, column=3, pady=15, sticky=S)
    
    
    tea_10 = Label(tea_frame, image=img50, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    tea_10.grid(row=3, column=4, padx=20)
    tea_10_name = Label(tea_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Black tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    tea_10_name.grid(row=4, column=4, sticky=N)
    tea_10_info = Button(tea_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Black tea", 1, 75))
    tea_10_info.grid(row=4, column=4, pady=15, sticky=S)

def milk():

    global milk_frame,searchbox
    
    milk_frame = Frame(root, bg="#0E0E0E")   
    milk_frame.rowconfigure((0,1,2,3,4,5), weight=1)
    milk_frame.columnconfigure((0,1,2,3,4,5), weight=1)
    milk_frame.grid(row=1, rowspan=3, columnspan=4, sticky='news')

    Button(milk_frame, image=img11, command=toggle_win3, bd=0, bg='#0E0E0E', activebackground='#0E0E0E').place(x=5, y=10)
    
    search = Label(milk_frame, image=img16, bg="#0E0E0E")
    search.grid(row=0, columnspan=6, pady=20, sticky=N)
    
    searchbox = Entry(milk_frame, width=65, bg="#000000", bd=0,fg="#FFFFFF", font=("Microsoft YaHei UI Light", 11, "bold"))
    searchbox.grid(row=0, columnspan=6, pady=29, sticky=N)
    searchbox.config(insertbackground="#FFFFFF")

    search_icon = Button(milk_frame, image=img17, bg="#0E0E0E", bd=0, activebackground='#0E0E0E',command=Searchclick)
    search_icon.place(x=910 ,y=21)

    milk_1 = Label(milk_frame, image=img51, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    milk_1.grid(row=1, column=0, padx=30)
    milk_1_name = Label(milk_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Fleue De Cao", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    milk_1_name.grid(row=2, column=0, sticky=N)
    milk_1_info = Button(milk_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Fleue De Cao", 1, 80))
    milk_1_info.grid(row=2, column=0, pady=15, sticky=S)


    milk_2 = Label(milk_frame, image=img52, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    milk_2.grid(row=1, column=1, padx=20)
    milk_2_name = Label(milk_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Iced Chocolate", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    milk_2_name.grid(row=2, column=1, sticky=N)
    milk_2_info = Button(milk_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Iced Chocolate", 1, 70))
    milk_2_info.grid(row=2, column=1, pady=15, sticky=S)


    milk_3 = Label(milk_frame, image=img53, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    milk_3.grid(row=1, column=2, padx=20)
    milk_3_name = Label(milk_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Cocoa", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    milk_3_name.grid(row=2, column=2, sticky=N)
    milk_3_info = Button(milk_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Cocoa", 1, 65))
    milk_3_info.grid(row=2, column=2, pady=15, sticky=S)


    milk_4 = Label(milk_frame, image=img54, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    milk_4.grid(row=1, column=3, padx=20)
    milk_4_name = Label(milk_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Dark Chocolate", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    milk_4_name.grid(row=2, column=3, sticky=N)
    milk_4_info = Button(milk_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Dark Chocolate", 1, 75))
    milk_4_info.grid(row=2, column=3, pady=15, sticky=S)
    

    milk_5 = Label(milk_frame, image=img55, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    milk_5.grid(row=1, column=4, padx=20)
    milk_5_name = Label(milk_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Strawberry Milk", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    milk_5_name.grid(row=2, column=4, sticky=N)
    milk_5_info = Button(milk_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Strawberry Milk", 1, 65))
    milk_5_info.grid(row=2, column=4, pady=15, sticky=S)
    

    milk_6 = Label(milk_frame, image=img56, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    milk_6.grid(row=3, column=0, padx=30)
    milk_6_name = Label(milk_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Signature Chocolate", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    milk_6_name.grid(row=4, column=0, sticky=N)
    milk_6_info = Button(milk_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Signature Chocolate", 1, 80))
    milk_6_info.grid(row=4, column=0, pady=15, sticky=S)
    

    milk_7 = Label(milk_frame, image=img57, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    milk_7.grid(row=3, column=1, padx=20)
    milk_7_name = Label(milk_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Green Tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    milk_7_name.grid(row=4, column=1, sticky=N)
    milk_7_info = Button(milk_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Green Tea", 1, 60))
    milk_7_info.grid(row=4, column=1, pady=15, sticky=S)
    

    milk_8 = Label(milk_frame, image=img58, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    milk_8.grid(row=3, column=2, padx=20)
    milk_8_name = Label(milk_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Pink Milk", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    milk_8_name.grid(row=4, column=2, sticky=N)
    milk_8_info = Button(milk_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Pink Milk", 1, 60))
    milk_8_info.grid(row=4, column=2, pady=15, sticky=S)
    

    milk_9 = Label(milk_frame, image=img59, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    milk_9.grid(row=3, column=3, padx=20)
    milk_9_name = Label(milk_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Thai Tea", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    milk_9_name.grid(row=4, column=3, sticky=N)
    milk_9_info = Button(milk_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Thai Tea", 1, 60))
    milk_9_info.grid(row=4, column=3, pady=15, sticky=S)
    
    
    milk_10 = Label(milk_frame, image=img60, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    milk_10.grid(row=3, column=4, padx=20)
    milk_10_name = Label(milk_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Chocolate Frappe", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    milk_10_name.grid(row=4, column=4, sticky=N)
    milk_10_info = Button(milk_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Chocolate Frappe", 1, 100))
    milk_10_info.grid(row=4, column=4, pady=15, sticky=S)
    
def fruit():

    global fruit_frame,searchbox
    

    fruit_frame = Frame(root, bg="#0E0E0E")   
    fruit_frame.rowconfigure((0,1,2,3,4,5), weight=1)
    fruit_frame.columnconfigure((0,1,2,3,4,5), weight=1)
    fruit_frame.grid(row=1, rowspan=3, columnspan=4, sticky='news')

    Button(fruit_frame, image=img11, command=toggle_win4, bd=0, bg='#0E0E0E', activebackground='#0E0E0E').place(x=5, y=10)
    
    search = Label(fruit_frame, image=img16, bg="#0E0E0E")
    search.grid(row=0, columnspan=6, pady=20, sticky=N)
    
    searchbox = Entry(fruit_frame, width=65, bg="#000000", bd=0,fg="#FFFFFF", font=("Microsoft YaHei UI Light", 11, "bold"))
    searchbox.grid(row=0, columnspan=6, pady=29, sticky=N)
    searchbox.config(insertbackground="#FFFFFF")

    search_icon = Button(fruit_frame, image=img17, bg="#0E0E0E", bd=0, activebackground='#0E0E0E',command=Searchclick)
    search_icon.place(x=910 ,y=21)

    fruit_1 = Label(fruit_frame, image=img61, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    fruit_1.grid(row=1, column=0, padx=30)
    fruit_1_name = Label(fruit_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Watermelon Smoothie", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    fruit_1_name.grid(row=2, column=0, sticky=N)
    fruit_1_info = Button(fruit_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Watermelon Smoothie", 1, 60))
    fruit_1_info.grid(row=2, column=0, pady=15, sticky=S)


    fruit_2 = Label(fruit_frame, image=img62, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    fruit_2.grid(row=1, column=1, padx=20)
    fruit_2_name = Label(fruit_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Lemon Juice", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    fruit_2_name.grid(row=2, column=1, sticky=N)
    fruit_2_info = Button(fruit_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Lemon Juice", 1, 65))
    fruit_2_info.grid(row=2, column=1, pady=15, sticky=S)


    fruit_3 = Label(fruit_frame, image=img63, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    fruit_3.grid(row=1, column=2, padx=20)
    fruit_3_name = Label(fruit_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Kiwi Juice", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    fruit_3_name.grid(row=2, column=2, sticky=N)
    fruit_3_info = Button(fruit_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Kiwi Juice", 1, 65))
    fruit_3_info.grid(row=2, column=2, pady=15, sticky=S)


    fruit_4 = Label(fruit_frame, image=img64, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    fruit_4.grid(row=1, column=3, padx=20)
    fruit_4_name = Label(fruit_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Honey Passion Fruit Juice", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    fruit_4_name.grid(row=2, column=3, sticky=N)
    fruit_4_info = Button(fruit_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Honey Passion Fruit Juice", 1, 70))
    fruit_4_info.grid(row=2, column=3, pady=15, sticky=S)
    

    fruit_5 = Label(fruit_frame, image=img65, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    fruit_5.grid(row=1, column=4, padx=20)
    fruit_5_name = Label(fruit_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Apple Juice", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    fruit_5_name.grid(row=2, column=4, sticky=N)
    fruit_5_info = Button(fruit_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Apple Juice", 1, 60))
    fruit_5_info.grid(row=2, column=4, pady=15, sticky=S)
    

    fruit_6 = Label(fruit_frame, image=img66, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    fruit_6.grid(row=3, column=0, padx=30)
    fruit_6_name = Label(fruit_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Red Grape Juice", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    fruit_6_name.grid(row=4, column=0, sticky=N)
    fruit_6_info = Button(fruit_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Red Grape Juice", 1, 70))
    fruit_6_info.grid(row=4, column=0, pady=15, sticky=S)
    

    fruit_7 = Label(fruit_frame, image=img67, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    fruit_7.grid(row=3, column=1, padx=20)
    fruit_7_name = Label(fruit_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Orange juice", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    fruit_7_name.grid(row=4, column=1, sticky=N)
    fruit_7_info = Button(fruit_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Orange juice", 1, 60))
    fruit_7_info.grid(row=4, column=1, pady=15, sticky=S)
    

    fruit_8 = Label(fruit_frame, image=img68, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    fruit_8.grid(row=3, column=2, padx=20)
    fruit_8_name = Label(fruit_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Berry Juice", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    fruit_8_name.grid(row=4, column=2, sticky=N)
    fruit_8_info = Button(fruit_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Berry Juice", 1, 70))
    fruit_8_info.grid(row=4, column=2, pady=15, sticky=S)
    

    fruit_9 = Label(fruit_frame, image=img69, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    fruit_9.grid(row=3, column=3, padx=20)
    fruit_9_name = Label(fruit_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Lychee juice", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    fruit_9_name.grid(row=4, column=3, sticky=N)
    fruit_9_info = Button(fruit_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Lychee juice", 1, 70))
    fruit_9_info.grid(row=4, column=3, pady=15, sticky=S)
    
    
    fruit_10 = Label(fruit_frame, image=img70, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    fruit_10.grid(row=3, column=4, padx=20)
    fruit_10_name = Label(fruit_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Strawberry Yogurt", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    fruit_10_name.grid(row=4, column=4, sticky=N)
    fruit_10_info = Button(fruit_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Strawberry Yogurt", 1, 90))
    fruit_10_info.grid(row=4, column=4, pady=15, sticky=S)

def cake():

    global cake_frame,searchbox
    

    cake_frame = Frame(root, bg="#0E0E0E")   
    cake_frame.rowconfigure((0,1,2,3,4,5), weight=1)
    cake_frame.columnconfigure((0,1,2,3,4,5), weight=1)
    cake_frame.grid(row=1, rowspan=3, columnspan=4, sticky='news')

    Button(cake_frame, image=img11, command=toggle_win5, bd=0, bg='#0E0E0E', activebackground='#0E0E0E').place(x=5, y=10)
    
    search = Label(cake_frame, image=img16, bg="#0E0E0E")
    search.grid(row=0, columnspan=6, pady=20, sticky=N)
    
    searchbox = Entry(cake_frame, width=65, bg="#000000", bd=0,fg="#FFFFFF", font=("Microsoft YaHei UI Light", 11, "bold"))
    searchbox.grid(row=0, columnspan=6, pady=29, sticky=N)
    searchbox.config(insertbackground="#FFFFFF")

    search_icon = Button(cake_frame, image=img17, bg="#0E0E0E", bd=0, activebackground='#0E0E0E',command=Searchclick)
    search_icon.place(x=910 ,y=21)

    cake_1 = Label(cake_frame, image=img71, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    cake_1.grid(row=1, column=0, padx=30)
    cake_1_name = Label(cake_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Blueberry Cheesecake", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    cake_1_name.grid(row=2, column=0, sticky=N)
    cake_1_info = Button(cake_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Blueberry Cheesecake", 1, 40))
    cake_1_info.grid(row=2, column=0, pady=15, sticky=S)


    cake_2 = Label(cake_frame, image=img72, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    cake_2.grid(row=1, column=1, padx=20)
    cake_2_name = Label(cake_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Coconut Cake", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    cake_2_name.grid(row=2, column=1, sticky=N)
    cake_2_info = Button(cake_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Coconut Cake", 1, 140))
    cake_2_info.grid(row=2, column=1, pady=15, sticky=S)


    cake_3 = Label(cake_frame, image=img73, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    cake_3.grid(row=1, column=2, padx=20)
    cake_3_name = Label(cake_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Chocolate Cake", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    cake_3_name.grid(row=2, column=2, sticky=N)
    cake_3_info = Button(cake_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Chocolate Cake", 1, 110))
    cake_3_info.grid(row=2, column=2, pady=15, sticky=S)


    cake_4 = Label(cake_frame, image=img74, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    cake_4.grid(row=1, column=3, padx=20)
    cake_4_name = Label(cake_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Egg Yolk Thread Cake", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    cake_4_name.grid(row=2, column=3, sticky=N)
    cake_4_info = Button(cake_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Egg Yolk Thread Cake", 1, 110))
    cake_4_info.grid(row=2, column=3, pady=15, sticky=S)
    

    cake_5 = Label(cake_frame, image=img75, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    cake_5.grid(row=1, column=4, padx=20)
    cake_5_name = Label(cake_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Strawberry Cake", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    cake_5_name.grid(row=2, column=4, sticky=N)
    cake_5_info = Button(cake_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Strawberry Cake", 1, 110))
    cake_5_info.grid(row=2, column=4, pady=15, sticky=S)
    

    cake_6 = Label(cake_frame, image=img76, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    cake_6.grid(row=3, column=0, padx=30)
    cake_6_name = Label(cake_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Jerry Cake", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    cake_6_name.grid(row=4, column=0, sticky=N)
    cake_6_info = Button(cake_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Jerry Cake", 1, 170))
    cake_6_info.grid(row=4, column=0, pady=15, sticky=S)
    

    cake_7 = Label(cake_frame, image=img77, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    cake_7.grid(row=3, column=1, padx=20)
    cake_7_name = Label(cake_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Crepe Cake", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    cake_7_name.grid(row=4, column=1, sticky=N)
    cake_7_info = Button(cake_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Crepe Cake", 1, 150))
    cake_7_info.grid(row=4, column=1, pady=15, sticky=S)
    

    cake_8 = Label(cake_frame, image=img78, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    cake_8.grid(row=3, column=2, padx=20)
    cake_8_name = Label(cake_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Purple Cheesecake", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    cake_8_name.grid(row=4, column=2, sticky=N)
    cake_8_info = Button(cake_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Purple Cheesecake", 1, 160))
    cake_8_info.grid(row=4, column=2, pady=15, sticky=S)
    

    cake_9 = Label(cake_frame, image=img79, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    cake_9.grid(row=3, column=3, padx=20)
    cake_9_name = Label(cake_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Caramel Cake", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    cake_9_name.grid(row=4, column=3, sticky=N)
    cake_9_info = Button(cake_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Caramel Cake", 1, 110))
    cake_9_info.grid(row=4, column=3, pady=15, sticky=S)
    
    
    cake_10 = Label(cake_frame, image=img80, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    cake_10.grid(row=3, column=4, padx=20)
    cake_10_name = Label(cake_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Lemon Cheesecake", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    cake_10_name.grid(row=4, column=4, sticky=N)
    cake_10_info = Button(cake_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Lemon Cheesecake", 1, 120))
    cake_10_info.grid(row=4, column=4, pady=15, sticky=S)

def bakery():

    global bakery_frame,searchbox
    

    bakery_frame = Frame(root, bg="#0E0E0E")   
    bakery_frame.rowconfigure((0,1,2,3,4,5), weight=1)
    bakery_frame.columnconfigure((0,1,2,3,4,5), weight=1)
    bakery_frame.grid(row=1, rowspan=3, columnspan=4, sticky='news')

    Button(bakery_frame, image=img11, command=toggle_win6, bd=0, bg='#0E0E0E', activebackground='#0E0E0E').place(x=5, y=10)
    
    search = Label(bakery_frame, image=img16, bg="#0E0E0E")
    search.grid(row=0, columnspan=6, pady=20, sticky=N)
    
    searchbox = Entry(bakery_frame, width=65, bg="#000000", bd=0,fg="#FFFFFF", font=("Microsoft YaHei UI Light", 11, "bold"))
    searchbox.grid(row=0, columnspan=6, pady=29, sticky=N)
    searchbox.config(insertbackground="#FFFFFF")

    search_icon = Button(bakery_frame, image=img17, bg="#0E0E0E", bd=0, activebackground='#0E0E0E',command=Searchclick)
    search_icon.place(x=910 ,y=21)

    bakery_1 = Label(bakery_frame, image=img81, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    bakery_1.grid(row=1, column=0, padx=30)
    bakery_1_name = Label(bakery_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Sausage Roll", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    bakery_1_name.grid(row=2, column=0, sticky=N)
    bakery_1_info = Button(bakery_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Sausage Roll", 1, 85))
    bakery_1_info.grid(row=2, column=0, pady=15, sticky=S)


    bakery_2 = Label(bakery_frame, image=img82, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    bakery_2.grid(row=1, column=1, padx=20)
    bakery_2_name = Label(bakery_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Chocolate Cookie", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    bakery_2_name.grid(row=2, column=1, sticky=N)
    bakery_2_info = Button(bakery_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Chocolate Cookie", 1, 75))
    bakery_2_info.grid(row=2, column=1, pady=15, sticky=S)


    bakery_3 = Label(bakery_frame, image=img83, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    bakery_3.grid(row=1, column=2, padx=20)
    bakery_3_name = Label(bakery_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Chicken Pie", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    bakery_3_name.grid(row=2, column=2, sticky=N)
    bakery_3_info = Button(bakery_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Chicken Pie", 1, 90))
    bakery_3_info.grid(row=2, column=2, pady=15, sticky=S)


    bakery_4 = Label(bakery_frame, image=img84, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    bakery_4.grid(row=1, column=3, padx=20)
    bakery_4_name = Label(bakery_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Donut", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    bakery_4_name.grid(row=2, column=3, sticky=N)
    bakery_4_info = Button(bakery_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Donut", 1, 70))
    bakery_4_info.grid(row=2, column=3, pady=15, sticky=S)
    

    bakery_5 = Label(bakery_frame, image=img85, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    bakery_5.grid(row=1, column=4, padx=20)
    bakery_5_name = Label(bakery_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Chocolate Donut", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    bakery_5_name.grid(row=2, column=4, sticky=N)
    bakery_5_info = Button(bakery_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Chocolate Donut", 1, 75))
    bakery_5_info.grid(row=2, column=4, pady=15, sticky=S)
    

    bakery_6 = Label(bakery_frame, image=img86, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    bakery_6.grid(row=3, column=0, padx=30)
    bakery_6_name = Label(bakery_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Custard Waffle", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    bakery_6_name.grid(row=4, column=0, sticky=N)
    bakery_6_info = Button(bakery_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Custard Waffle", 1, 85))
    bakery_6_info.grid(row=4, column=0, pady=15, sticky=S)
    

    bakery_7 = Label(bakery_frame, image=img87, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    bakery_7.grid(row=3, column=1, padx=20)
    bakery_7_name = Label(bakery_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Butterfly Biscuit", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    bakery_7_name.grid(row=4, column=1, sticky=N)
    bakery_7_info = Button(bakery_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Butterfly Biscuit", 1, 70))
    bakery_7_info.grid(row=4, column=1, pady=15, sticky=S)
    

    bakery_8 = Label(bakery_frame, image=img88, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    bakery_8.grid(row=3, column=2, padx=20)
    bakery_8_name = Label(bakery_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Almond Croissant", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    bakery_8_name.grid(row=4, column=2, sticky=N)
    bakery_8_info = Button(bakery_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Almond Croissant", 1, 85))
    bakery_8_info.grid(row=4, column=2, pady=15, sticky=S)
    

    bakery_9 = Label(bakery_frame, image=img89, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    bakery_9.grid(row=3, column=3, padx=20)
    bakery_9_name = Label(bakery_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Banana Muffin", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    bakery_9_name.grid(row=4, column=3, sticky=N)
    bakery_9_info = Button(bakery_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Banana Muffin", 1, 100))
    bakery_9_info.grid(row=4, column=3, pady=15, sticky=S)
    
    
    bakery_10 = Label(bakery_frame, image=img90, bg="#0E0E0E", activebackground="#0E0E0E", bd=0)
    bakery_10.grid(row=3, column=4, padx=20)
    bakery_10_name = Label(bakery_frame, bg="#0E0E0E", activebackground="#0E0E0E", bd=0,text="Pancake ", fg="#FFFFFF", font=("Microsoft YaHei UI Light", 12, "bold"))
    bakery_10_name.grid(row=4, column=4, sticky=N)
    bakery_10_info = Button(bakery_frame, image=img22, bg="#0E0E0E", activebackground="#0E0E0E", bd=0, command=lambda: add_item("Pancake", 1, 70))
    bakery_10_info.grid(row=4, column=4, pady=15, sticky=S)

def toggle_win0():

    global f0


    f0=Frame(search_frame, width=200, height=800, bg='#000000')
    f0.place(x=0, y=0)

    #buttons
    def bttn1(x, y, text, bcolor, fcolor, cmd):
     
        def on_entera1(e):
            myButton0['background'] = bcolor 
            myButton0['foreground']= '#FFFFFF'  #เปลี่ยนสีตัวหนังสือ เวลาชี้

        def on_leavea1(e):
            myButton0['background'] = fcolor
            myButton0['foreground']= '#FFFFFF'

        myButton0 = Button(f0, text=text, width=10, height=2, fg='#FFFFFF', bd=0, bg=fcolor
        , activeforeground='#262626', activebackground=bcolor
        , font=("Microsoft YaHei UI Light", 11, "bold"), command=cmd)
        
        myButton0.bind("<Enter>", on_entera1)
        myButton0.bind("<Leave>", on_leavea1)

        myButton0.place(x=x,y=y)

    bttn1(50,80,'COFFEE', '#000000', '#000000', menu_h1)
    bttn1(50,160,'TEA', '#000000', '#000000', tea)
    bttn1(50,240,'MILK', '#000000', '#000000', milk)
    bttn1(50,320,'FRUIT JUICE', '#000000', '#000000', fruit)
    bttn1(50,400,'CAKE', '#000000', '#000000', cake)
    bttn1(50,480,'BAKERY', '#000000', '#000000', bakery)
    bttn1(0,660,'Exit', '#000000', '#000000', quit)
    
    def dele():
        f0.destroy()

    Button(f0, image=img14, command=dele, border=0, bg='#000000', activebackground='#000000').place(x=5, y=10)
def toggle_win1():

    global f1


    f1=Frame(coffee_frame   , width=200, height=800, bg='#000000')
    f1.place(x=0, y=0)

    #buttons
    def bttn1(x, y, text, bcolor, fcolor, cmd):
     
        def on_entera1(e):
            myButton1['background'] = bcolor 
            myButton1['foreground']= '#FFFFFF'  #เปลี่ยนสีตัวหนังสือ เวลาชี้

        def on_leavea1(e):
            myButton1['background'] = fcolor
            myButton1['foreground']= '#FFFFFF'

        myButton1 = Button(f1, text=text, width=10, height=2, fg='#FFFFFF', bd=0, bg=fcolor
        , activeforeground='#262626', activebackground=bcolor
        , font=("Microsoft YaHei UI Light", 11, "bold"), command=cmd)
        
        myButton1.bind("<Enter>", on_entera1)
        myButton1.bind("<Leave>", on_leavea1)

        myButton1.place(x=x,y=y)

    bttn1(50,80,'COFFEE', '#000000', '#000000', menu_h1)
    bttn1(50,160,'TEA', '#000000', '#000000', tea)
    bttn1(50,240,'MILK', '#000000', '#000000', milk)
    bttn1(50,320,'FRUIT JUICE', '#000000', '#000000', fruit)
    bttn1(50,400,'CAKE', '#000000', '#000000', cake)
    bttn1(50,480,'BAKERY', '#000000', '#000000', bakery)
    bttn1(0,660,'Exit', '#000000', '#000000', quit)
    
    def dele():
        f1.destroy()

    Button(f1, image=img14, command=dele, border=0, bg='#000000', activebackground='#000000').place(x=5, y=10)
def toggle_win2():

    global f2


    f2=Frame(tea_frame, width=200, height=800, bg='#000000')
    f2.place(x=0, y=0)

    #buttons
    def bttn2(x, y, text, bcolor, fcolor, cmd):
     
        def on_entera2(e):
            myButton2['background'] = bcolor 
            myButton2['foreground']= '#FFFFFF'  #เปลี่ยนสีตัวหนังสือ เวลาชี้

        def on_leavea2(e):
            myButton2['background'] = fcolor
            myButton2['foreground']= '#FFFFFF'

        myButton2 = Button(f2, text=text, width=10, height=2, fg='#FFFFFF', bd=0, bg=fcolor
        , activeforeground='#262626', activebackground=bcolor
        , font=("Microsoft YaHei UI Light", 11, "bold"), command=cmd)
        
        myButton2.bind("<Enter>", on_entera2)
        myButton2.bind("<Leave>", on_leavea2)

        myButton2.place(x=x,y=y)

    bttn2(50,80,'COFFEE', '#000000', '#000000', menu_h1)
    bttn2(50,160,'TEA', '#000000', '#000000', tea)
    bttn2(50,240,'MILK', '#000000', '#000000', milk)
    bttn2(50,320,'FRUIT JUICE', '#000000', '#000000', fruit)
    bttn2(50,400,'CAKE', '#000000', '#000000', cake)
    bttn2(50,480,'BAKERY', '#000000', '#000000', bakery)
    bttn2(0,660,'Exit', '#000000', '#000000', quit)
    
    def dele():
        f2.destroy()

    Button(f2, image=img14, command=dele, border=0, bg='#000000', activebackground='#000000').place(x=5, y=10)
def toggle_win3():

    global f3


    f3=Frame(milk_frame, width=200, height=800, bg='#000000')
    f3.place(x=0, y=0)

    #buttons
    def bttn3(x, y, text, bcolor, fcolor, cmd):
     
        def on_entera3(e):
            myButton3['background'] = bcolor 
            myButton3['foreground']= '#FFFFFF'  #เปลี่ยนสีตัวหนังสือ เวลาชี้

        def on_leavea3(e):
            myButton3['background'] = fcolor
            myButton3['foreground']= '#FFFFFF'

        myButton3 = Button(f3, text=text, width=10, height=2, fg='#FFFFFF', bd=0, bg=fcolor
        , activeforeground='#262626', activebackground=bcolor
        , font=("Microsoft YaHei UI Light", 11, "bold"), command=cmd)
        
        myButton3.bind("<Enter>", on_entera3)
        myButton3.bind("<Leave>", on_leavea3)

        myButton3.place(x=x,y=y)

    bttn3(50,80,'COFFEE', '#000000', '#000000', menu_h1)
    bttn3(50,160,'TEA', '#000000', '#000000', tea)
    bttn3(50,240,'MILK', '#000000', '#000000', milk)
    bttn3(50,320,'FRUIT JUICE', '#000000', '#000000', fruit)
    bttn3(50,400,'CAKE', '#000000', '#000000', cake)
    bttn3(50,480,'BAKERY', '#000000', '#000000', bakery)
    bttn3(0,660,'Exit', '#000000', '#000000', quit)
    
    def dele():
        f3.destroy()

    Button(f3, image=img14, command=dele, border=0, bg='#000000', activebackground='#000000').place(x=5, y=10)
def toggle_win4():

    global f4


    f4=Frame(fruit_frame, width=200, height=800, bg='#000000')
    f4.place(x=0, y=0)

    #buttons
    def bttn4(x, y, text, bcolor, fcolor, cmd):
     
        def on_entera4(e):
            myButton4['background'] = bcolor 
            myButton4['foreground']= '#FFFFFF'  #เปลี่ยนสีตัวหนังสือ เวลาชี้

        def on_leavea4(e):
            myButton4['background'] = fcolor
            myButton4['foreground']= '#FFFFFF'

        myButton4 = Button(f4, text=text, width=10, height=2, fg='#FFFFFF', bd=0, bg=fcolor
        , activeforeground='#262626', activebackground=bcolor
        , font=("Microsoft YaHei UI Light", 11, "bold"), command=cmd)
        
        myButton4.bind("<Enter>", on_entera4)
        myButton4.bind("<Leave>", on_leavea4)

        myButton4.place(x=x,y=y)

    bttn4(50,80,'COFFEE', '#000000', '#000000', menu_h1)
    bttn4(50,160,'TEA', '#000000', '#000000', tea)
    bttn4(50,240,'MILK', '#000000', '#000000', milk)
    bttn4(50,320,'FRUIT JUICE', '#000000', '#000000', fruit)
    bttn4(50,400,'CAKE', '#000000', '#000000', cake)
    bttn4(50,480,'BAKERY', '#000000', '#000000', bakery)
    bttn4(0,660,'Exit', '#000000', '#000000', quit)
    
    def dele():
        f4.destroy()

    Button(f4, image=img14, command=dele, border=0, bg='#000000', activebackground='#000000').place(x=5, y=10)
def toggle_win5():

    global f5


    f5=Frame(cake_frame, width=200, height=800, bg='#000000')
    f5.place(x=0, y=0)

    #buttons
    def bttn5(x, y, text, bcolor, fcolor, cmd):
     
        def on_entera5(e):
            myButton5['background'] = bcolor 
            myButton5['foreground']= '#FFFFFF'  #เปลี่ยนสีตัวหนังสือ เวลาชี้

        def on_leavea5(e):
            myButton5['background'] = fcolor
            myButton5['foreground']= '#FFFFFF'

        myButton5 = Button(f5, text=text, width=10, height=2, fg='#FFFFFF', bd=0, bg=fcolor
        , activeforeground='#262626', activebackground=bcolor
        , font=("Microsoft YaHei UI Light", 11, "bold"), command=cmd)
        
        myButton5.bind("<Enter>", on_entera5)
        myButton5.bind("<Leave>", on_leavea5)

        myButton5.place(x=x,y=y)

    bttn5(50,80,'COFFEE', '#000000', '#000000', menu_h1)
    bttn5(50,160,'TEA', '#000000', '#000000', tea)
    bttn5(50,240,'MILK', '#000000', '#000000', milk)
    bttn5(50,320,'FRUIT JUICE', '#000000', '#000000', fruit)
    bttn5(50,400,'CAKE', '#000000', '#000000', cake)
    bttn5(50,480,'BAKERY', '#000000', '#000000', bakery)
    bttn5(0,660,'Exit', '#000000', '#000000', quit)
    
    def dele():
        f5.destroy()

    Button(f5, image=img14, command=dele, border=0, bg='#000000', activebackground='#000000').place(x=5, y=10)
def toggle_win6():

    global f6


    f6=Frame(bakery_frame, width=200, height=800, bg='#000000')
    f6.place(x=0, y=0)

    #buttons
    def bttn6(x, y, text, bcolor, fcolor, cmd):
     
        def on_entera6(e):
            myButton6['background'] = bcolor 
            myButton6['foreground']= '#FFFFFF'  #เปลี่ยนสีตัวหนังสือ เวลาชี้

        def on_leavea6(e):
            myButton6['background'] = fcolor
            myButton6['foreground']= '#FFFFFF'

        myButton6 = Button(f6, text=text, width=10, height=2, fg='#FFFFFF', bd=0, bg=fcolor
        , activeforeground='#262626', activebackground=bcolor
        , font=("Microsoft YaHei UI Light", 11, "bold"), command=cmd)
        
        myButton6.bind("<Enter>", on_entera6)
        myButton6.bind("<Leave>", on_leavea6)

        myButton6.place(x=x,y=y)

    bttn6(50,80,'COFFEE', '#000000', '#000000', menu_h1)
    bttn6(50,160,'TEA', '#000000', '#000000', tea)
    bttn6(50,240,'MILK', '#000000', '#000000', milk)
    bttn6(50,320,'FRUIT JUICE', '#000000', '#000000', fruit)
    bttn6(50,400,'CAKE', '#000000', '#000000', cake)
    bttn6(50,480,'BAKERY', '#000000', '#000000', bakery)
    bttn6(0,660,'Exit', '#000000', '#000000', quit)
    
    def dele():
        f6.destroy()

    Button(f6, image=img14, command=dele, border=0, bg='#000000', activebackground='#000000').place(x=5, y=10)

def contac():
    global contac1

    contac1 = Frame(root, bg="#0E0E0E")   
    contac1.rowconfigure(0, weight=1)
    contac1.columnconfigure(0, weight=1)
    contac1.grid(row=1, rowspan=3, columnspan=4, sticky='news')

    Label(top3, image=img24, bg="#000000").place(y=150)
    Label(contac1, image=img23, bg="#0E0E0E").grid(rowspan=3, column=4)


def cart():
    global cart1, treeview, code2
    cart1 = Frame(root, bg="#0E0E0E")
    cart1.grid(row=1, rowspan=3, columnspan=4, sticky='news')

    Label(top3, image=img13, bg="#000000").place(y=150)                     #-------------
    Label(cart1, image=img19, bg="#0E0E0E").place(x=35, y=8)                #Logo Cart
    bg_cart = Label(cart1, image=img18, bg="#0E0E0E")
    bg_cart.pack(pady=60)                                                   #BG 

    code1 = Label(image=img91, bg="#000000")
    code1.place(x=500, y=660)
# --------------- # --------------- # --------------- 
    code2 = Entry(width=32, bg="#0E0E0E", bd=0,fg="#FFFFFF", font=("Microsoft YaHei UI Light", 11, "bold"))
    code2.get()
    code2.delete(0, END)
    code2.insert(0, "Code")
    code2.bind('<FocusIn>', on_entry_click_5)
    code2.bind('<FocusOut>', on_focusout_5)
    code2.place(x=510, y=670)
    code2.config(insertbackground="#FFFFFF")

    delete_button = Button(image=img92, command=delete_selected, activebackground="#000000", bd=0, bg="#000000")
    delete_button.place(x=970, y=630)


    # สร้าง style สำหรับ Treeview
    style = ttk.Style()
    style.configure("Treeview", bg="#0E0E0E", fg="#FFFFFF")
    

    # สร้าง Treeview สำหรับแสดงรายการสินค้าในตะกร้า
    treeview = ttk.Treeview(columns=("ID","name", "quantity", "price"), selectmode="extended", style="Treeview", height=15)
    treeview.place(x=250, y=300)
    

    # กำหนดคอลัมน์ของ Treeview
    treeview.heading("ID", text="ID", anchor='center')
    treeview.heading("name", text="Name", anchor='center')
    treeview.heading("quantity", text="Quantity", anchor='center')
    treeview.heading("price", text="Price", anchor='center')

    treeview.column("#0", width=0, minwidth=0)

    update_tree()
    # สร้าง Button เพื่อคำนวณราคารวม
    total_button = Button(image=img30, command=lambda: calculate_total(treeview), bg="#000000", bd=0, activebackground="#000000")
    total_button.place(x=550, y=750)
    
cart_0 = []

def add_item(name,qty,price):
    cart_0.append([name,qty,price])
    print(cart_0)

def update_tree():
    treeview.delete(*treeview.get_children())
    id_1 = 1
    for i,data in enumerate(cart_0):
        treeview.insert('', 'end', values=(id_1,data[0],data[1],data[2]))
        id_1 += 1



def calculate_total(treeview):
    global total_price
    total_price = 0
    discount = 0
    code = code2.get()
    if code in ['Z45PGB', '60A1R2', 'F0P4JR']:
        discount = 30
    for item in treeview.get_children():
        quantity = int(treeview.item(item, "values")[2])
        price = int(treeview.item(item, "values")[3])
        total_price += quantity * price
    total_price -= discount
    if total_price < 0:
        total_price = 0
    messagebox.showinfo("Total", f"Total Price: {total_price} baht")

        




def on_entry_click_5(event):
    if code2.get() == "Code":
       code2.delete(0, "end")
       code2.insert(0, '')
       code2.config(fg = '#D2D2D2', show="")

def on_focusout_5(event):
    if code2.get() == "":
        code2.insert(0, "Code")
        code2.config(fg = '#D2D2D2', show="")
        

def delete_selected():
    global cart_0
    selected_item = treeview.selection()[0]
    item_values = treeview.item(selected_item, "values")
    item_name = item_values[1]
    for i, item in enumerate(cart_0):
        if item[0] == item_name:
            del cart_0[i]
            break
    update_tree()

createconnection()
root = mainwindow()
img1 = PhotoImage(file="image/logo.png").subsample(4,4)
img2 = PhotoImage(file="image/Login.png").subsample(2,2)
img3 = PhotoImage(file="image/Name.png").subsample(2,2)
img4 = PhotoImage(file="image/singup.png").subsample(2,2)
img5 = PhotoImage(file="image/zcf.png").subsample(2,2)
img6 = PhotoImage(file="image/Logo.png").subsample(6,6)
img7 = PhotoImage(file="image/home.png").subsample(3,3)
img8 = PhotoImage(file="image/menu.png").subsample(3,3)
img9 = PhotoImage(file="image/basket.png").subsample(7,7)
img10 = PhotoImage(file="image/usericon.png").subsample(3,3)
img11 = PhotoImage(file="image/menu_icon.png")
img12 = PhotoImage(file="image/help.png").subsample(3,3)
img13 = PhotoImage(file="image/----.png")
img14 = PhotoImage(file="image/close2.png")
img15 = PhotoImage(file="image/[].png").subsample(1,1)
img16 = PhotoImage(file="image/search.png")
img17 = PhotoImage(file="image/search_icon.png")
img18 = PhotoImage(file="image/bgcarf.png")
img19 = PhotoImage(file="image/carf.png").subsample(2,2)
img20 = PhotoImage(file="image/home_page.png")
img21 = PhotoImage(file="image/welcome_homepage.png")
img22 = PhotoImage(file="image/add_to_cart.png")
img23 = PhotoImage(file="image/contact_page.png")
img24 = PhotoImage(file="image/----2.png")
img25 = PhotoImage(file="image/eyeopen.png")
img26 = PhotoImage(file="image/eyeclose.png")
img27 = PhotoImage(file="image/-----scroll.png")
img28 = PhotoImage(file="image/Singup_page.png")
img29 = PhotoImage(file="image/button_singin.png")
img30 = PhotoImage(file="image/Checkout.png").subsample(2,2)

#menu coffee
img31 = PhotoImage(file="image/menu_coffee/Espresso.png").subsample(1,1)
img32 = PhotoImage(file="image/menu_coffee/Latte.png").subsample(1,1)
img33 = PhotoImage(file="image/menu_coffee/Cappuccino.png").subsample(1,1)
img34 = PhotoImage(file="image/menu_coffee/Affogato.png").subsample(1,1)
img35 = PhotoImage(file="image/menu_coffee/Americano.png").subsample(1,1)
img36 = PhotoImage(file="image/menu_coffee/Mocha.png").subsample(1,1)
img37 = PhotoImage(file="image/menu_coffee/Matcha-Espresso.png").subsample(1,1)
img38 = PhotoImage(file="image/menu_coffee/Dalgona-Coffee.png").subsample(1,1)
img39 = PhotoImage(file="image/menu_coffee/Caramel-Macchiato.png").subsample(1,1)
img40 = PhotoImage(file="image/menu_coffee/White-Choc-Macchiato.png").subsample(1,1)

#menu tea
img41 = PhotoImage(file="image/menu_tea/1Matcha_Latte.png").subsample(1,1)
img42 = PhotoImage(file="image/menu_tea/2Green-Tea.png").subsample(1,1)
img43 = PhotoImage(file="image/menu_tea/3Thai_Iced_Ted.png").subsample(1,1)
img44 = PhotoImage(file="image/menu_tea/4Jasmine_Tea.png").subsample(1,1)
img45 = PhotoImage(file="image/menu_tea/5Gold_Red_Tea.png").subsample(1,1)
img46 = PhotoImage(file="image/menu_tea/6Peanut_Butter_Tea.png").subsample(1,1)
img47 = PhotoImage(file="image/menu_tea/7peach-tea.jpg").subsample(1,1)
img48 = PhotoImage(file="image/menu_tea/8Lemon_Tea.png").subsample(1,1)
img49 = PhotoImage(file="image/menu_tea/9Taiwan_Tea.png").subsample(1,1)
img50 = PhotoImage(file="image/menu_tea/10black-tea.png").subsample(1,1)

#menu milk
img51 = PhotoImage(file="image/menu_milk/1Fleue De Cao.png").subsample(1,1)
img52 = PhotoImage(file="image/menu_milk/2Iced-Chocolate.png").subsample(1,1)
img53 = PhotoImage(file="image/menu_milk/3Cocoa.png").subsample(1,1)
img54 = PhotoImage(file="image/menu_milk/4Dark-Chocolate.png").subsample(1,1)
img55 = PhotoImage(file="image/menu_milk/5Strawberry-Milk.png").subsample(1,1)
img56 = PhotoImage(file="image/menu_milk/6Signature-Chocolate-Drink.png").subsample(1,1)
img57 = PhotoImage(file="image/menu_milk/7Green-Tea.png").subsample(1,1)
img58 = PhotoImage(file="image/menu_milk/8Pink-Milk.png").subsample(1,1)
img59 = PhotoImage(file="image/menu_milk/9Thai-Tea.png").subsample(1,1)
img60 = PhotoImage(file="image/menu_milk/10Chocolate-Frappe.png").subsample(1,1)

#menu fruit
img61 = PhotoImage(file="image/menu_fruit/1Watermelon.png").subsample(1,1)
img62 = PhotoImage(file="image/menu_fruit/2Lemon.png").subsample(1,1)
img63 = PhotoImage(file="image/menu_fruit/3Kiwi.png").subsample(1,1)
img64 = PhotoImage(file="image/menu_fruit/4Honey-passion-fruit-juice.png").subsample(1,1)
img65 = PhotoImage(file="image/menu_fruit/5Apple.png").subsample(1,1)
img66 = PhotoImage(file="image/menu_fruit/6Red-Grape.png").subsample(1,1)
img67 = PhotoImage(file="image/menu_fruit/8Berry.png").subsample(1,1)
img68 = PhotoImage(file="image/menu_fruit/8Berry.png").subsample(1,1)
img69 = PhotoImage(file="image/menu_fruit/9Lychee.png").subsample(1,1)
img70 = PhotoImage(file="image/menu_fruit/10Strawberry-Yogurt-Smoothie.png").subsample(1,1)

#menu cake
img71 = PhotoImage(file="image/menu_cake/1Blueberry-Cheesecake.png").subsample(1,1)
img72 = PhotoImage(file="image/menu_cake/2Coconut-Cake.png").subsample(1,1)
img73 = PhotoImage(file="image/menu_cake/3Chocolate-Cake.png").subsample(1,1)
img74 = PhotoImage(file="image/menu_cake/4Egg-Yolk-Thread-Cake.png").subsample(1,1)
img75 = PhotoImage(file="image/menu_cake/5Strawberry-Cake.png").subsample(1,1)
img76 = PhotoImage(file="image/menu_cake/6Jerry-Cake.png").subsample(1,1)
img77 = PhotoImage(file="image/menu_cake/7crepe-cake.png").subsample(1,1)
img78 = PhotoImage(file="image/menu_cake/8Purple-Cheesecake.png").subsample(1,1)
img79 = PhotoImage(file="image/menu_cake/9Caramel-Cake.png").subsample(1,1)
img80 = PhotoImage(file="image/menu_cake/10Lemon-Cheesecake.png").subsample(1,1)

#menu bakery
img81 = PhotoImage(file="image/menu_bakery/1Sausage-Roll.png").subsample(1,1)
img82 = PhotoImage(file="image/menu_bakery/2Chocolate-Cookie.png").subsample(1,1)
img83 = PhotoImage(file="image/menu_bakery/3Chicken-Pie.png").subsample(1,1)
img84 = PhotoImage(file="image/menu_bakery/4Donut.png").subsample(1,1)
img85 = PhotoImage(file="image/menu_bakery/5Chocolate-Donut..png").subsample(1,1)
img86 = PhotoImage(file="image/menu_bakery/6Custard-Waffle.png").subsample(1,1)
img87 = PhotoImage(file="image/menu_bakery/7Butterfly-Biscuit.png").subsample(1,1)
img88 = PhotoImage(file="image/menu_bakery/8Almond-Croissant.png").subsample(1,1)
img89 = PhotoImage(file="image/menu_bakery/9Banana-muffin.png").subsample(1,1)
img90 = PhotoImage(file="image/menu_bakery/10Pancake.png").subsample(1,1)

#image cart
img91 = PhotoImage(file="image/------cart.png")
img92 = PhotoImage(file="image/Delete_menu.png").subsample(3,3)

price_dc = 0
total_price = 0
treeview = ttk.Treeview()
userinfo = StringVar()  #user data
pwdinfo = StringVar()  #pwd data
createframe()
root.wm_iconphoto(False, img1) 
root.mainloop()
cursor.close()
conn.close()