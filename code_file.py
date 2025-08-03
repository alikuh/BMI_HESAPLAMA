from tkinter import *

window = Tk()
window.minsize(300,250)
window.maxsize(300,250)
window.title("BMI HESAPLAMA")
window.configure(background="gray")

# Kilo girdisi
label1 = Label(text="Kilonuzu giriniz(kg)")
label1.config(bg="white")
label1.pack(padx=10, pady=10)

entry1 = Entry()
entry1.config(width=20)
entry1.pack()


# Boy girdisi
label2 = Label(text="Boyunuzu giriniz(cm)")
label2.config(bg="white")
label2.pack(padx=10, pady=10)

entry2 = Entry()
entry2.config(width=20)
entry2.pack()


def hesapla():
    kilo = entry1.get()
    boy = entry2.get()

    if kilo == "" or boy == "":
        label3.config(text="Bos bırakmayınız")
        return

    try:
        kilo = float(kilo)
        boy = float(boy) / 100
    except ValueError:
        label3.config(text="Lütfen geçerli sayı giriniz")
        entry1.delete(0, END)
        entry2.delete(0, END)
        return

    bmi = (kilo) / (boy*boy)
    label3.config(text=f"BMI: {bmi:.2f}")
    if(bmi<18.5):
        label4.config(text="İdeal kilonuzdan zayıfsınız")
    elif(18.5<=bmi<25):
        label4.config(text="İdeal kilodasınız.")
    elif(25<=bmi<30):
        label4.config(text="İdeal kilonuzdan biraz fazlasınız")
    elif(30<=bmi<35):
        label4.config(text="1.dereceden obezsiniz")
    elif(35<=bmi<40):
        label4.config(text="2.dereceden obezsiniz")
    else:
        label4.config(text="3.dereceden obezsiniz")


# Button
buton1 = Button(text="Hesapla",command=hesapla)
buton1.config(bg="green")
buton1.pack(padx=10, pady=20)

# Sonuç yazısı
label3 = Label()
label3.config(bg="gray",fg="black")
label3.pack()

label4 = Label()
label4.config(bg="gray",fg="black")
label4.pack()

imza = Label(text="Ali Kuh")
imza.config(bg="gray",fg="black")
imza.place(x=250,y=220)



window.mainloop()