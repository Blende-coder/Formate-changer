import customtkinter as ctk
from tkinterdnd2 import TkinterDnD, DND_FILES
from PIL import Image
import moviepy.editor as mp
from tkinter import filedialog, messagebox

ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("blue")

def switch_mode(mode):
    global current_mode
    current_mode = mode
    if mode == "image":
        main_title.configure(text="Image Format")
        format_dd.configure(values=["png", "jpg", "jpeg", "bmp", "gif", "tiff", "ico"])
        format_var.set("png")
        drop_lbl.configure(text="Drop your image here")
        drop_icon.configure(text="🖼️")
        browse_btn.configure(command=lambda: handle_browse("image"))
        convert_btn.configure(text="Convert Image", command=convert_image)
    else:
        main_title.configure(text="Video Format")
        format_dd.configure(values=["mp4", "avi", "mov", "mkv", "flv", "mp3"])
        format_var.set("mp4")
        drop_lbl.configure(text="Drop your video here")
        drop_icon.configure(text="🎬")
        browse_btn.configure(command=lambda: handle_browse("video"))
        convert_btn.configure(text="Convert Video", command=convert_video)

def convert_image(file_path=None):
    if file_path is None:
        file_path = filedialog.askopenfilename(title="Select Image", filetypes=[('Images', '*.png;*.jpg;*.jpeg;*.bmp;*.gif;*.tiff')])
    if not file_path:
        return
    output_format = format_var.get()
    output_file = filedialog.asksaveasfilename(defaultextension=f".{output_format}", filetypes=[(output_format.upper(), f"*.{output_format}")])
    if not output_file:
        return
    try:
        img = Image.open(file_path)
        img.save(output_file, output_format.upper())
        messagebox.showinfo("Success", f"Image saved as {output_file}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def convert_video(file_path=None):
    if file_path is None:
        file_path = filedialog.askopenfilename(title="Select Video", filetypes=[('Videos', '*.mp4;*.avi;*.mov;*.mkv;*.flv')])
    if not file_path:
        return
    output_format = format_var.get()
    output_file = filedialog.asksaveasfilename(defaultextension=f".{output_format}", filetypes=[(output_format.upper(), f"*.{output_format}")])
    if not output_file:
        return
    try:
        clip = mp.VideoFileClip(file_path)
        codecs = {
            'mp4': 'libx264',
            'avi': 'png',
            'mov': 'libx264',
            'mkv': 'libx264',
            'flv': 'libx264'
        }
        codec = codecs.get(output_format, 'libx264')
        clip.write_videofile(output_file, codec=codec)
        messagebox.showinfo("Success", f"Video saved as {output_file}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def handle_browse(mode):
    if mode == "image":
        filetypes = [('Images', '*.png;*.jpg;*.jpeg;*.bmp;*.gif;*.tiff')]
    else:
        filetypes = [('Videos', '*.mp4;*.avi;*.mov;*.mkv;*.flv')]
    file_path = filedialog.askopenfilename(title="Browse", filetypes=filetypes)
    if file_path:
        if mode == "image":
            convert_image(file_path)
        else:
            convert_video(file_path)

def on_drop(event):
    file_path = event.data.strip("{}")
    lower_path = file_path.lower()
    if current_mode == "image" and lower_path.endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif', '.tiff')):
        convert_image(file_path)
    elif current_mode == "video" and lower_path.endswith(('.mp4', '.avi', '.mov', '.mkv', '.flv')):
        convert_video(file_path)
    else:
        messagebox.showwarning("Unsupported File", "Please drop a valid file.")

def show_menu(event=None):
    menu_box.place(relx=0.07, rely=0.11)
    menu_box.lift()
    root.after(50, lambda: root.bind("<Button-1>", on_root_click))

def hide_menu(event=None):
    menu_box.place_forget()
    root.unbind("<Button-1>")

def on_root_click(event):
    widget_path = str(event.widget)
    if not (widget_path.startswith(str(menu_box)) or widget_path.startswith(str(menu_icon))):
        hide_menu()

def menu_settings():
    messagebox.showinfo("Settings", "kyu chiya jetna hai chalo !!")
def menu_about():
    messagebox.showinfo("About", "Media Format Converter\nv1.0\nCreated with Python & CustomTkinter.")
def menu_exit():
    root.destroy()

root = TkinterDnD.Tk()
root.title("Media Format Converter")
root.geometry("660x560")
root.resizable(False, False)
app = ctk.CTkFrame(root, width=660, height=560)
app.pack(fill="both", expand=True)
current_mode = "image"

topbar = ctk.CTkFrame(app, fg_color="#1976d2", height=54)
topbar.pack(fill="x", side="top")
menu_icon = ctk.CTkButton(
    topbar, width=40, height=40, text="☰", font=("Arial",22),
    fg_color="#1976d2", hover_color="#1565c0", command=show_menu
)
menu_icon.place(x=10, y=6)
title_lbl = ctk.CTkLabel(
    topbar, text="Media Format Converter", font=("Arial", 18, "bold"), text_color="white"
)
title_lbl.place(relx=0.5, y=27, anchor="center")

# --- Floating menu with image/video toggles! ---
menu_box = ctk.CTkFrame(
    app, width=170, height=210, corner_radius=16, fg_color="#ffffff",
    border_width=2, border_color="#1976d2"
)
ctk.CTkLabel(menu_box, text="Menu", font=("Arial", 15, "bold"), text_color="#1976d2").pack(pady=(12,10))
ctk.CTkButton(menu_box, text="Image Format Changer", font=("Arial", 12), fg_color="#e3eafc", text_color="#1976d2", command=lambda:[switch_mode("image"), hide_menu()]).pack(pady=(0,8), padx=12, fill="x")
ctk.CTkButton(menu_box, text="Video Format Changer", font=("Arial", 12), fg_color="#e3eafc", text_color="#1976d2", command=lambda:[switch_mode("video"), hide_menu()]).pack(pady=(0,8), padx=12, fill="x")
ctk.CTkButton(menu_box, text="Settings", font=("Arial", 12), fg_color="#e3eafc", text_color="#1976d2", command=menu_settings).pack(pady=(0,8), padx=12, fill="x")
ctk.CTkButton(menu_box, text="About", font=("Arial", 12), fg_color="#e3eafc", text_color="#1976d2", command=menu_about).pack(pady=(0,8), padx=12, fill="x")
ctk.CTkButton(menu_box, text="Exit", font=("Arial", 12), fg_color="#e3eafc", text_color="#1976d2", command=menu_exit).pack(padx=12, fill="x")
menu_box.place_forget()

sidebar = ctk.CTkFrame(app, fg_color="#f4f6fa", width=165)
sidebar.place(x=0, y=54, relheight=0.88)
side_head = ctk.CTkLabel(sidebar, text="Quick Tools", font=("Arial", 12, "bold"),
                         text_color="white", fg_color="#1e88e5",
                         anchor="w", width=165)
side_head.pack(fill="x", pady=(0, 12))
main_title = ctk.CTkLabel(sidebar, text="Image Format", font=("Arial", 11, "bold"), text_color="#212121")
main_title.pack(anchor="w", padx=16)
format_var = ctk.StringVar(value="png")
format_dd = ctk.CTkComboBox(sidebar, variable=format_var, width=120,
                            values=["png", "jpg", "jpeg", "bmp", "gif", "tiff"])
format_dd.pack(pady=(0, 10), padx=14)
ctk.CTkLabel(sidebar, text="Brightness", font=("Arial", 11),
             text_color="#212121", fg_color="#f4f6fa").pack(anchor="w", padx=16)
ctk.CTkSlider(sidebar, from_=0, to=100, width=120).pack(padx=12)
ctk.CTkLabel(sidebar, text="Contrast", font=("Arial", 11),
             text_color="#212121", fg_color="#f4f6fa").pack(anchor="w", padx=16)
ctk.CTkSlider(sidebar, from_=0, to=100, width=120).pack(padx=12)

main_area = ctk.CTkFrame(app, fg_color="white", width=370, height=370)
main_area.place(x=190, y=75)
drop_frame = ctk.CTkFrame(main_area, width=320, height=230, corner_radius=10,
                          fg_color="white", border_color="#bdbdbd", border_width=2)
drop_frame.place(relx=0.5, rely=0.44, anchor="center")
drop_icon = ctk.CTkLabel(drop_frame, text="🖼️", font=("Arial", 43),
                         text_color="#1976d2", fg_color="white")
drop_icon.pack(pady=(20, 8))
drop_lbl = ctk.CTkLabel(drop_frame, text="Drop your image here",
                        font=("Arial", 10, "bold"), text_color="#757575",
                        fg_color="white", justify="center")
drop_lbl.pack(pady=(0,2))
browse_btn = ctk.CTkButton(drop_frame, text="📁 Browse", font=("Arial", 12, "bold"),
                           fg_color="#f0f0f0", text_color="#1976d2",
                           command=lambda: handle_browse("image"))
browse_btn.pack(pady=(15, 12))
drop_lbl.drop_target_register(DND_FILES)
drop_lbl.dnd_bind('<<Drop>>', on_drop)

btn_frame = ctk.CTkFrame(app, fg_color="white", height=80)
btn_frame.pack(side="bottom", fill="x", pady=(0, 16))
convert_btn = ctk.CTkButton(btn_frame, text="Convert Image",
                            font=("Arial", 14, "bold"), fg_color="#1976d2",
                            width=210, height=44, command=convert_image)
convert_btn.grid(row=0, column=0, padx=(90, 10), pady=20)
clear_btn = ctk.CTkButton(btn_frame, text="Clear",
                          font=("Arial", 14, "bold"), fg_color="white",
                          text_color="#212121", width=110, height=44,
                          border_width=2, border_color="#212121")
clear_btn.grid(row=0, column=2, padx=8, pady=15)

switch_mode(current_mode)

root.mainloop()
