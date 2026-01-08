from tkinter import *
import os
import requests
#for sound effect
import pygame
pygame.mixer.init()
pygame.mixer.music.load("sound.mp3")
def getActivity(event):
    try:
        pygame.mixer.music.play()
        response = requests.get("https://bored-api.appbrewery.com/random")
        response.raise_for_status()
        data = response.json()
        canvas.itemconfig(canvas_tap,text =data["activity"],width = 200,font=("Comic Sans MS", 15,"italic") )
    except requests.exceptions.HTTPError as e:
        if e == 429:
            canvas.itemconfig(canvas_tap, text="Too Many Requests, Try Again Later.",width = 200,font=("Comic Sans MS", 15,"italic") )
        else:
            canvas.itemconfig(canvas_tap, text="HTTP error occurred.",width = 200,font=("Comic Sans MS", 15,"italic") )
window = Tk()
window.title("R U BORED")
canvas = Canvas(width=500, height=700)
background_path = os.path.join("imgs","background.png")
background = PhotoImage(file=background_path)
canvas.create_image(250,350, image = background)
canvas.grid(row=0, column=0)

Circle_path = os.path.join("imgs","circle.png")
Circle = PhotoImage(file=Circle_path)
CircleImg = canvas.create_image(250,350,image = Circle)
canvas_tap = canvas.create_text(250,350,text="Bored",font=("Comic Sans MS",20,"bold"))
canvas.tag_bind(CircleImg,"<Button-1>",getActivity)
canvas.tag_bind(CircleImg, "<Enter>", lambda e: canvas.config(cursor="hand2")) #hover
canvas.tag_bind(CircleImg, "<Leave>", lambda e: canvas.config(cursor=""))

canvas.create_text(250,480,text="Un-bored you in a second.",font=("Comic Sans MS", 20,"italic"),fill="white")

window.mainloop()