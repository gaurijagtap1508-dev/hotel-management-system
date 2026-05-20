from tkinter import*
from tkinter import messagebox
from tkinter import ttk
from tkinter import scrolledtext

tk=Tk()
tk.title("master")
tk.state("zoom")
tk["bg"]='white'


Label(text= ' HOTEL MANAGEMENT SYSTEAM',font="arial 25 bold",fg='yellow',bg='black').place(x=0, y=128, height=50, width=1600)
img1 = PhotoImage(file='ho5.png')
img_label = Label(tk, image=img1)
img_label.place(x=0, y=0,height=122,width=1680)
img2 = PhotoImage(file='logo.png')
img_label2 = Label(tk, image=img2)
img_label2.place(x=5, y=0,height=120,width=120)
Label(text= 'Menu',font="arial 15 bold",fg='yellow',bg='black').place(x=0, y=180, height=30, width=200)
Label(text= 'COUSTOMER',font="arial 10 bold ",fg='yellow',bg='black').place(x=0, y=220, height=30, width=200)
Label(text= 'BOOKING',font="arial 10 bold",fg='yellow',bg='black').place(x=0, y=260, height=30, width=200)
Label(text= 'DETAILS',font="arial 10 bold",fg='yellow',bg='black').place(x=0, y=300, height=30, width=200)
Label(text= 'REPORT',font="arial 10 bold",fg='yellow',bg='black').place(x=0, y=340, height=30, width=200)
Label(text= 'LOGOUT',font="arial 10 bold",fg='yellow',bg='black').place(x=0, y=380, height=30, width=200)
img3 = PhotoImage(file='hotel10.png')
img_label3 = Label(tk, image=img3)
img_label3.place(x=5, y=410,height=200,width=200)

img4 = PhotoImage(file='png12.png')
img_label4 = Label(tk, image=img4)
img_label4.place(x=5, y=600,height=200,width=200)

Label(text='ROOM BOOKING ',font="arial 15 bold",fg='yellow',bg='black').place(x=200, y=200, height=30, width=1500)

frame3=LabelFrame(tk,bd=5,bg='white').place(x=230,y=250,height=700,width=550)

Label(frame3,text="Costumer Details",fg="black",font="arial 15 bold",bg="white",).place(x=240,y=245)

Label(frame3,text="Customer phone No",fg="black",font="arial 15 bold",bg="white",).place(x=240,y=280)
Entry(frame3,bg="white",fg="black",bd=4,font="arial 15 bold").place(x=450,y=280,width=300,height=30)

Label(frame3,text="check-in Data",fg="black",font="arial 15 bold",bg="white",).place(x=240,y=330)
Entry(frame3,bg="white",fg="black",bd=4,font="arial 15 bold").place(x=450,y=330,width=300,height=30)


Label(frame3,text="Room Type",fg="black",font="arial 15 bold",bg="white",).place(x=240,y=380)
combo1=ttk.Combobox(font="arial 15 bold")
combo1['value']=('Single Room', 'Double Room', 'Twin Room', 'Triple Room', 'Quad Room', 'Bed-Specific Rooms', 'Queen Room', 'King Room', 'Hollywood Twin Room', 'Double-Double Room')
combo1.place(x=450,y=380,width=300,height=30)

Label(frame3,text=" Available Room",fg="black",font="arial 15 bold",bg="white",).place(x=240,y=430)
combo1=ttk.Combobox(font="arial 15 bold")
combo1['value']=("1", "2", "3", "4", "5", "6", "7", "8", "9", "10",
"11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24",
"25", "26", "27", "28", "29", "30", "31", "32", "33", "34", "35", "36", "37", "38", "39", "40", "41", "42", "43", "44",
"45", "46", "47", "48", "49", "50", "51", "52", "53", "54", "55", "56", "57", "58", "59", "60", "61", "62",
"63", "64", "65", "66", "67", "68", "69", "70", "71", "72", "73", "74", "75", "76", "77", "78", "79", "80",
"81", "82", "83", "84", "85", "86", "87", "88", "89", "90", "91", "92", "93", "94", "95", "96", "97", "98", "99", "100")
combo1.place(x=450,y=430,width=300,height=30)


Label(frame3,text="Meal",fg="black",font="arial 15 bold",bg="white",).place(x=240,y=480)
combo1=ttk.Combobox(font="arial 15 bold")
combo1['value']=('Breakfast','Brunch','Brunch','Lunch','Afternoon', 'Tea','Supper','Dinner','Midnight', 'Snack')
combo1.place(x=450,y=480,width=300,height=30)

Label(frame3,text="No of Days",fg="black",font="arial 15 bold",bg="white",).place(x=240,y=530)
Entry(frame3,bg="white",fg="black",bd=4,font="arial 15 bold").place(x=450,y=530,width=300,height=30)

Label(frame3,text="Paid Tax",fg="black",font="arial 15 bold",bg="white",).place(x=240,y=580)
Entry(frame3,bg="white",fg="black",bd=4,font="arial 15 bold").place(x=450,y=580,width=300,height=30)

Label(frame3,text="Actual Total",fg="black",font="arial 15 bold",bg="white",).place(x=240,y=630)
Entry(frame3,bg="white",fg="black",bd=4,font="arial 15 bold").place(x=450,y=630,width=300,height=30)

Label(frame3,text="Total Cost",fg="black",font="arial 15 bold",bg="white",).place(x=240,y=680)
Entry(frame3,bg="white",fg="black",bd=4,font="arial 15 bold").place(x=450,y=680,width=300,height=30)

Button(frame3,text="Save",fg='yellow',bg='black',bd=3,font="arial 15 bold",height=1,width=10).place(x=250,y=750)
Button(frame3,text="Update",fg='yellow',bg='black',bd=3,font="arial 15 bold",height=1,width=10).place(x=375,y=750)
Button(frame3,text="Delete",fg='yellow',bg='black',bd=3,font="arial 15 bold",height=1,width=10).place(x=495,y=750)
Button(frame3,text="Reset",fg='yellow',bg='black',bd=3,font="arial 15 bold",height=1,width=10).place(x=630,y=750)
Button(frame3,text="Bill",fg='yellow',bg='black',bd=2,font="arial 15 bold",height=0,width=5).place(x=250,y=705)

frame2=LabelFrame(tk,bd=5,bg='white').place(x=790,y=250,height=250,width=250)
Label(frame2,text="Name:Gauri",fg="black",font="arial 15 bold",bg="white",).place(x=800,y=260)
Label(frame3,text="Gender:Female",fg="black",font="arial 15 bold",bg="white",).place(x=800,y=300)
Label(frame3,text="Email:gauri@123",fg="black",font="arial 15 bold",bg="white",).place(x=800,y=340)
Label(frame3,text="Nationality:Indian",fg="black",font="arial 15 bold",bg="white",).place(x=800,y=380)
Label(frame3,text="Address:Mumbai",fg="black",font="arial 15 bold",bg="white",).place(x=800,y=420)
Label(frame3,text="Contant no:9881175659",fg="black",font="arial 15 bold",bg="white",).place(x=800,y=460)

img5 = PhotoImage(file='room.png')
img_label4 = Label(tk, image=img5)
img_label4.place(x=1100, y=250,height=250,width=500)

frame1=LabelFrame(tk,bd=5,bg='white').place(x=790,y=510,height=60,width=1000)
Label(frame1,text="View customer details & search system",fg="black",font="arial 15 bold",bg="white",).place(x=810,y=500)
Button(frame1,text="Search By",fg='white',bg='red',bd=2,font="arial 12 bold",height=0,width=10).place(x=800,y=525)

option_frame = Frame(frame1, bg="white", bd=2)
option_frame.place(x=920, y=525, width=250, height=40)

Label(option_frame, text="Select Option:", fg="black", bg="white", font="Arial 12 bold").place(x=5, y=5)

combo1 = ttk.Combobox(option_frame, font="Arial 12 bold", state="readonly")
combo1['values'] = ()
combo1.place(x=120, y=5, width=120, height=30)

Button(frame3,text="SEARCH",fg='white',bg='green',bd=3,font="arial 12 bold",height=1,width=10).place(x=1290,y=522)
Entry(frame3,bg="white",fg="black",bd=4,font="arial 15 bold").place(x=1180,y=524,width=100,height=30)

Button(frame3,text='SHOW ALL',fg='white',bg='green',bd=3,font="arial 12 bold",height=1,width=10).place(x=1400,y=522)
########
frame2 = LabelFrame(tk, bg="white")
frame2.place(height=600, width=800, x=20, y=790)

# Treeview Frame
frame4 = LabelFrame(tk, bg="white")
frame4.place(height=700, width=800, x=790, y=590)

y_scroll = Scrollbar(frame4, orient=VERTICAL)
x_scroll = Scrollbar(frame4, orient=HORIZONTAL)

columns = ("Mobile","Check-in","Check-out","Room Type","Room No","Meal","No of Days","paid tax",'actual Toatl','totak cost')

hotel_table = ttk.Treeview(frame4, columns=columns, yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set)
y_scroll.config(command=hotel_table.yview)
x_scroll.config(command=hotel_table.xview)
y_scroll.place(x=1450, y=0, height=400)
x_scroll.place(x=0, y=130, width=100)

for col in columns:
    hotel_table.heading(col, text=col.title())
hotel_table['show'] = 'headings'
hotel_table.place(x=0, y=0, width=1450, height=200)

tk.mainloop()


