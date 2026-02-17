from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import pickle
import numpy as np 

root = Tk()
root.title("Diyabet Tahmin Sistemi 🏥")
root.geometry("610x600")
root.configure(background="#afe6ed")

# İkon ve Arka Plan Ayarları
icon = PhotoImage(file="diabet1.png")
root.iconphoto(False, icon)

background_image = Image.open("resim.jpg")
background_photo = ImageTk.PhotoImage(background_image)
background_label = Label(root, image=background_photo)
background_label.place(relwidth=1, relheight=1)
background_label.image = background_photo  

with open("diabetes_model.pkl", "rb") as file:
    model = pickle.load(file)

with open("scaler.pkl", "rb") as file:
    scaler = pickle.load(file)

import numpy as np

import numpy as np

import numpy as np

import numpy as np

import numpy as np

def diabet_open():
    global bmi  

    if not name.get().strip() or not surname.get().strip():
        messagebox.showwarning("Eksik Bilgi!", "Lütfen adınızı ve soyadınızı girin.")
        return  

    try:
        pregnancies = int(pre.get()) if pre.get() != "" else None
        glucose = int(gl.get()) if gl.get() != "" else None
        blood_pressure = int(bl.get()) if bl.get() != "" else None
        skin_thickness = int(skinT.get()) if skinT.get() != "" else None
        insulin = float(ins.get()) if ins.get() != "" else None
        bmi_value = float(bmi.get()) if bmi.get() != "" else None
        diabetes_pedigree = float(genetik.get()) if genetik.get() != "" else None
        age_value = int(age.get()) if age.get() != "" else None

        if None in [glucose, blood_pressure, bmi_value, age_value]:
            messagebox.showwarning("Eksik Bilgi!", "Glucose, BloodPressure, BMI ve Age boş bırakılamaz.")
            return  

        user_input = np.array([[pregnancies, glucose, blood_pressure,
                                skin_thickness, insulin, bmi_value,
                                diabetes_pedigree, age_value]])

        user_input_scaled = scaler.transform(user_input)


        prediction = model.predict(user_input_scaled)[0]

        user_name = name.get().capitalize()
        user_surname = surname.get().capitalize()

        if prediction == 1:
            result_text = f"Sayın {user_name} {user_surname},sonuç: ⚠️ **Diyabet Riski Var!**"
            result_label.config(text=result_text, fg="red")
        else:
            result_text = f"Sayın {user_name} {user_surname},sonuç: ✅ **Diyabet Riski Yok.**"
            result_label.config(text=result_text, fg="green")

        result_label.update_idletasks() 
        messagebox.showinfo("Tahmin Sonucu", result_text)

    except ValueError:
        messagebox.showwarning("Hatalı Giriş!", "Lütfen tüm alanları doğru formatta doldurun.")

    
#Info Label
infoLabel = LabelFrame(root, bd=2, relief=RIDGE, background="#afe6ed")
infoLabel.place(x=40, y=50, width=535, height=350)

namelabel = Label(infoLabel, font=("arial",12), text="Adınız", foreground="#C71E52", background="#afe6ed")
namelabel.place(x=15, y=10)

surnamelabel = Label(infoLabel, font=("arial",12), text="Soyadınız", foreground="#C71E52", background="#afe6ed" )
surnamelabel.place(x=15, y=40)

prelabel = Label(infoLabel, font=("arial",12), text="Hamilelik Sayısı", foreground="#C71E52", background="#afe6ed" )
prelabel.place(x=15, y=70)

gllabel = Label(infoLabel, font=("arial",12), text="Kan Şekeri Seviyesi", foreground="#C71E52", background="#afe6ed" )
gllabel.place(x=15, y=100)

bllabel = Label(infoLabel, font=("arial",12), text="Kan Basıncı", foreground="#C71E52", background="#afe6ed" )
bllabel.place(x=15, y=130)

skinTlabel = Label(infoLabel, font=("arial",12), text="Deri Kıvrımı Kalınlığı", foreground="#C71E52", background="#afe6ed" )
skinTlabel.place(x=15, y=160)

inslabel = Label(infoLabel, font=("arial",12), text="İnsülin", foreground="#C71E52", background="#afe6ed" )
inslabel.place(x=15, y=190)

bmılabel = Label(infoLabel, font=("arial",12), text="Vücut Kitle İndeksi", foreground="#C71E52", background="#afe6ed" )
bmılabel.place(x=15, y=220)

genetiklabel = Label(infoLabel, font=("arial",12), text="Genetik Diyabet Riski", foreground="#C71E52", background="#afe6ed" )
genetiklabel.place(x=15, y=250)

agelabel = Label(infoLabel, font=("arial",12), text="Yaş", foreground="#C71E52", background="#afe6ed" )
agelabel.place(x=15, y=280)

resultLabel = LabelFrame(root, bd=2, relief=RIDGE, background="#afe6ed")
resultLabel.place(x=40, y=420, width=535, height=150)

# Result Label
result_label = Label(root, font=("Arial", 14, "bold"), text="", fg="#000000", bg="#afe6ed")
result_label.place(x=50, y=450)

name = StringVar()
surname = StringVar()
pre = IntVar()
gl = IntVar()
bl = IntVar()
skinT = IntVar()
ins = IntVar()
bmi = DoubleVar()
genetik = DoubleVar()
age = IntVar()

nameEntry = Entry(infoLabel, font= ("arial",12), textvariable=name, width=15)
nameEntry.place(x=175, y=10)

surnameEntry = Entry(infoLabel, font= ("arial",12), textvariable=surname, width=15)
surnameEntry.place(x=175, y=40)

glEntry = Entry(infoLabel, font = ("arial",12), textvariable=gl, width=15)
glEntry.place(x=175, y=70)

preEntry = Entry(infoLabel, font= ("arial",12), textvariable=pre, width=15)
preEntry.place(x=175, y=100)

blEntry = Entry(infoLabel, font= ("arial",12), textvariable=bl, width=15)
blEntry.place(x=175, y=130)

skinTEntry = Entry(infoLabel, font= ("arial",12), textvariable=skinT, width=15)
skinTEntry.place(x=175, y=160)

insEntry = Entry(infoLabel, font=("arial",12), textvariable=ins, width=15)
insEntry.place(x=175, y=190)

bmiEntry = Entry(infoLabel, font=("arial",12), textvariable=bmi, width=15)
bmiEntry.place(x=175, y=220)

genetikEntry = Entry(infoLabel, font=("arial",12), textvariable=genetik, width=15)
genetikEntry.place(x=175, y=250)

ageEntry = Entry(infoLabel, font=("arial",12), textvariable=age, width=15)
ageEntry.place(x=175, y=280)

# Not Sahası
notlabel = Label(infoLabel, font=("Arial",10, "italic"), 
                 text="* Bu kısımları doldururken mutlaka doktorunuza danışarak doldurunuz", 
                 foreground="#4A4848", background="#afe6ed")
notlabel.place(x=10, y=320)

# Buton
correct_image = PhotoImage(master=infoLabel, file="buton.png")
correct_button = Button(master=infoLabel, image=correct_image, command=diabet_open, 
                        compound="left", background="#afe6ed", foreground="#D2B48C", 
                        font="Arial 10", width=30, height=30)
correct_button.photo = correct_image  
correct_button.place(x=480, y=305)

root.mainloop()


