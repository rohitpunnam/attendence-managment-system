import tkinter as tk
import random  # <-- NEW: We need this to pick random colors

# --- 1. Global variables to control the disco loop ---
disco_active = False  # Flag to check if disco mode is on
after_id = None       # Will store the ID of the .after() job

# --- 2. List of colors for the disco ---
disco_colors = [
    "#E53935", # Red
    "#1E88E5", # Blue
    "#43A047", # Green
    "#FDD835", # Yellow
    "#8E24AA", # Purple
    "#00ACC1", # Cyan
    "#D81B60", # Pink
    "#FFFFFF"  # White
    "#065EB1"  # White
    "#013009"  # White
    "#D4751B"  # White


    
]

# --- 3. The new function for the disco loop ---
def disco_loop():
    global disco_active, after_id
    
    # This function only runs if the disco_active flag is True
    if disco_active:
        # Pick a random color from our list
        color_hex = random.choice(disco_colors)
        
        # Update the background and label
        main_frame.config(bg=color_hex)
        
        # Make the label text white or black for readability
        text_color = "black" if color_hex in ["#FDD835", "#FFFFFF"] else "white"
        color_label.config(text="DISCO!", bg=color_hex, fg=text_color)
        
        # Schedule this *same function* to run again in 300ms
        after_id = root.after(300, disco_loop) # 300ms = 0.3 seconds

# --- 4. Function to start or stop the disco ---
def toggle_disco():
    global disco_active, after_id
    
    # Invert the flag (True becomes False, False becomes True)
    disco_active = not disco_active
    
    if disco_active:
        # If we just turned it ON, start the loop
        disco_loop()
    else:
        # If we just turned it OFF:
        # 1. Stop the next scheduled loop
        if after_id:
            root.after_cancel(after_id)
            after_id = None
        # 2. Reset the screen to "Off"
        change_color("Off", "black")

# --- 5. The original function, now modified ---
def change_color(color_name, hex_code):
    """
    This function now ALSO stops the disco loop
    if it's running.
    """
    global disco_active, after_id
    
    # <-- MODIFIED SECTION START -->
    # If disco mode is active, turn it off before changing color
    if disco_active:
        disco_active = False
        if after_id:
            root.after_cancel(after_id)
            after_id = None
    # <-- MODIFIED SECTION END -->
            
    # Change the background of the frame
    main_frame.config(bg=hex_code)
    
    # Update the text label
    if color_name == "Off":
        color_label.config(text="Torch is OFF", bg=hex_code, fg="white")
    else:
        text_color = "black" if color_name in ["White", "Yellow"] else "white"
        color_label.config(text=color_name, bg=hex_code, fg=text_color)

# --- 6. Create the main application window ---
root = tk.Tk()
root.title("Color Torch App")
root.geometry("400x600")
root.resizable(False, False)

# --- 7. Create the main frame ---
main_frame = tk.Frame(root, bg="black")
main_frame.grid(row=0, column=0, columnspan=3, sticky="nsew")

# --- 8. Create the text label ---
color_label = tk.Label(main_frame, text="Torch is OFF", font=("Helvetica", 24, "bold"), bg="black", fg="white")
color_label.place(relx=0.5, rely=0.5, anchor="center")

# --- 9. Create a frame to hold the buttons ---
button_frame = tk.Frame(root, bg="#DDDDDD")
button_frame.grid(row=1, column=0, columnspan=3, sticky="nsew")

# --- 10. Create the buttons ---
btn_red = tk.Button(button_frame, text="Red", bg="#E57373", command=lambda: change_color("Red", "#D32F2F"), width=10)
btn_green = tk.Button(button_frame, text="Green", bg="#81C784", command=lambda: change_color("Green", "#388E3C"), width=10)
btn_blue = tk.Button(button_frame, text="Blue", bg="#64B5F6", command=lambda: change_color("Blue", "#1976D2"), width=10)
btn_yellow = tk.Button(button_frame, text="Yellow", bg="#FFF176", command=lambda: change_color("Yellow", "#FBC02D"), width=10)
btn_white = tk.Button(button_frame, text="White", bg="#FFFFFF", command=lambda: change_color("White", "#FFFFFF"), width=10)
btn_off = tk.Button(button_frame, text="OFF", bg="#616161", fg="white", command=lambda: change_color("Off", "black"), width=10)

# <-- NEW DISCO BUTTON -->
btn_disco = tk.Button(button_frame, text="Disco", bg="#D81B60", fg="white", command=toggle_disco, width=22) # Make it wider

# --- 11. Place the buttons on the screen ---
btn_red.grid(row=0, column=0, padx=10, pady=10)
btn_green.grid(row=0, column=1, padx=10, pady=10)
btn_blue.grid(row=0, column=2, padx=10, pady=10)

btn_yellow.grid(row=1, column=0, padx=10, pady=10)
btn_white.grid(row=1, column=1, padx=10, pady=10)
btn_off.grid(row=1, column=2, padx=10, pady=10)

# <-- Place the new button on its own row -->
btn_disco.grid(row=2, column=0, columnspan=3, padx=10, pady=10)

# --- 12. Configure grid weights (same as before) ---
root.grid_rowconfigure(0, weight=10)
root.grid_rowconfigure(1, weight=1)
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)
root.grid_columnconfigure(2, weight=1)

button_frame.grid_columnconfigure(0, weight=1)
button_frame.grid_columnconfigure(1, weight=1)
button_frame.grid_columnconfigure(2, weight=1)

# --- 13. Start the application ---
root.mainloop()