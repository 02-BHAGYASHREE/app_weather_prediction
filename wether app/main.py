import tkinter as tk
from PIL import Image, ImageTk
import requests
from io import BytesIO
import os

# ----------------- Main Window -----------------
root = tk.Tk()
root.title("Weather App")
root.geometry("600x500")
root.resizable(False, False)

# Base folder (for images)
base_folder = os.path.dirname(os.path.abspath(__file__))

# ----------------- Format API Response -----------------
def format_response(weather):
    try:
        city = weather['name']
        condition = weather['weather'][0]['description']
        temp = weather['main']['temp']
        return f'City: {city}\nCondition: {condition}\nTemperature: {temp}°F'
    except:
        return 'There was a problem retrieving that information'

# ----------------- Open Weather Icon -----------------
def open_image(icon):
    size = int(frame_two.winfo_height() * 0.25)
    icon_url = f"http://openweathermap.org/img/wn/{icon}@2x.png"
    response = requests.get(icon_url)
    img_data = Image.open(BytesIO(response.content))
    img_data = img_data.resize((size, size), Image.Resampling.LANCZOS)
    img = ImageTk.PhotoImage(img_data)

    Weather_icon.delete("all")
    Weather_icon.create_image(0, 0, anchor='nw', image=img)
    Weather_icon.image = img  # keep reference

# ----------------- Get Weather -----------------
def get_weather(city):
    weather_key = '1a7878c8e5420249cf068122c05a07cf'  # apni OpenWeatherMap API key
    url = 'https://api.openweathermap.org/data/2.5/weather'
    params = {'APPID': weather_key, 'q': city, 'units': 'imperial'}
    try:
        response = requests.get(url, params=params)
        weather = response.json()
        result['text'] = format_response(weather)
        if 'weather' in weather:
            icon_name = weather['weather'][0]['icon']
            open_image(icon_name)
    except Exception as e:
        result['text'] = f"Error: {e}"

# ----------------- Load Background -----------------
bg_path = os.path.join(base_folder, "img", "bg.png")
if os.path.exists(bg_path):
    img_bg = Image.open(bg_path)
    img_bg = img_bg.resize((600, 500), Image.Resampling.LANCZOS)
    img_photo = ImageTk.PhotoImage(img_bg)
    bg_lbl = tk.Label(root, image=img_photo)
    bg_lbl.image = img_photo
    bg_lbl.place(x=0, y=0, width=600, height=500)
else:
    bg_lbl = tk.Label(root, bg='lightblue')
    bg_lbl.place(x=0, y=0, width=600, height=500)

# ----------------- Heading -----------------
heading_title = tk.Label(bg_lbl, text='Earth including over 200,000 cities',
                         fg='red', bg='white', font=('Times New Roman', 18, 'bold'))
heading_title.place(x=80, y=18)

# ----------------- Entry & Button Frame -----------------
frame_one = tk.Frame(bg_lbl, bg="#42c2f4", bd=5)
frame_one.place(x=80, y=60, width=450, height=50)

txt_box = tk.Entry(frame_one, font=('Times New Roman', 25), width=17)
txt_box.grid(row=0, column=0, sticky='w')

btn = tk.Button(frame_one, text='Get Weather', fg='green',
                font=('Times New Roman', 16, 'bold'),
                command=lambda: get_weather(txt_box.get()))
btn.grid(row=0, column=1, padx=10)

# ----------------- Weather Result Frame -----------------
frame_two = tk.Frame(bg_lbl, bg="#42c2f4", bd=5)
frame_two.place(x=80, y=130, width=450, height=300)

result = tk.Label(frame_two, font=('Arial', 14), bg='white',
                  justify='left', anchor='nw')
result.place(relwidth=1, relheight=1)

Weather_icon = tk.Canvas(frame_two, bg='white', bd=0, highlightthickness=0)
Weather_icon.place(relx=0.75, rely=0, relwidth=0.25, relheight=0.25)

# ----------------- Run App -----------------
root.mainloop()
