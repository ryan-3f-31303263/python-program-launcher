import os
import subprocess
import pyperclip
import pyautogui
import time
import tkinter
from tkinter import *

#folder path to pull the files from 
folder_path=""

def append_files(ipt_folder_path):
    '''
    recursivly return list paths fpr all file in the folder or folders in the folder
    '''
    opt=[]
    for item_l1 in os.listdir(ipt_folder_path):
        #check if a file or folder is found
        if item_l1.find('.') != -1:
            #file found, add to output list
            opt.append(ipt_folder_path+'/'+item_l1)
        else:
            #folder found, call self to get all the files within
            for item_l2 in append_files(ipt_folder_path+'/'+item_l1):
                opt.append(item_l2)
    return(opt)

def listbox_function(event):
    '''
    function for the listbox
    for when an item on the list is selected
    '''
    global program_name
    global program_path
    global program_index
    global currently_selected_program_name_var
    global currently_selected_program_path_var

    #update name and path to be displayed, index for executing
    program_index = program_selection.curselection()[0]
    currently_selected_program_name_var.set(program_name[program_selection.curselection()[0]])
    currently_selected_program_path_var.set(program_path[program_selection.curselection()[0]])

def execute_program_button_function():
    '''
    function for the execute button
    uses the terminal and clipboard to execute
    '''
    global program_path
    global program_index

    if program_index != -1:
        os.system("open /System/Applications/Utilities/Terminal.app")
        current_clipboard=pyperclip.paste()
        pyperclip.copy('python3'+' "'+program_path[program_index]+'"')
        time.sleep(0.25)
        pyautogui.hotkey('command', 'v', interval=0.25)
        pyperclip.copy(current_clipboard)
        pyautogui.press('enter')
        
def on_closing():
    #close terminal as well during closing
    subprocess.call(['osascript', '-e', 'tell application "Terminal" to quit'])
    window.destroy()

#declare
window=tkinter.Tk()

#getting info
window_wth=int(window.winfo_screenwidth()/1.5)
window_hit=int(window.winfo_screenheight()/1.5)

#settings
window.title("Python Program Launcher")
window.geometry(str(window_wth)+'x'+str(window_hit))
window.geometry('%dx%d+%d+%d' % (window_wth, window_hit, window.winfo_screenwidth()/2-window_wth/2, window.winfo_screenheight()/2-window_hit/2))
window.config(bg="#bec0b1")

#drawing the windows
left_frame = LabelFrame(window,bg="#bec0b1",fg='#31353f',text="Currently Selected",padx=15,pady=15,font=('Hiragino Sans GB', 18))
right_frame = LabelFrame(window,bg="#bec0b1",fg='#31353f',text="Detected Programs",padx=11,pady=15,font=('Hiragino Sans GB', 18))

left_frame.columnconfigure(0, weight=1)
right_frame.columnconfigure(0, weight=1)

left_frame.grid(sticky=NSEW,row=0,column=0)
right_frame.grid(sticky=E,row=0,column=1)

    #list of the detected programs
program_selection = Listbox(right_frame,width=51,height=25,bg='#1b2a22',fg='#3ad49d',font=('Hiragino Sans GB', 12))
program_selection.pack(fill=BOTH)

    #the currently selected program
currently_selected_program_name_var = StringVar()
currently_selected_program_path_var = StringVar()
currently_selected_program_name_lable = Label(left_frame,width=60,pady=5,textvariable=currently_selected_program_name_var,bg='#1b2a22',fg='#3ad49d',font=('Hiragino Sans GB', 12),justify="left",anchor="w")
currently_selected_program_path_lable = Label(left_frame,width=60,pady=5,textvariable=currently_selected_program_path_var,bg='#1b2a22',fg='#3ad49d',font=('Hiragino Sans GB', 12),justify="left",anchor="w")

currently_selected_program_name_lable.pack()
currently_selected_program_path_lable.pack()

    #the button to execute the program
execute_program_button = Button(left_frame,width=20,height=2,highlightbackground="#bec0b1",foreground="#7c7f82",text='Execute Program',font=('Hiragino Sans GB', 16), command=execute_program_button_function)
execute_program_button.pack(pady=25)

program_selection.bind("<<ListboxSelect>>", listbox_function)

#get list of python files
pythons_list=append_files(folder_path)

program_name=[]
program_path=[]
program_index=-1

#seperating the file list into their path and names
for item in pythons_list:
    #get only python fiels
    if item[item.find('.'):] == '.py':
        program_name.append(item[item.rfind('/')+1:]) #extract name
        program_path.append(item) #path

#populating program selection list
for item in program_name:
    program_selection.insert(END, item)

window.protocol("WM_DELETE_WINDOW", on_closing)
window.mainloop()