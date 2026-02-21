import os, base64, threading
import customtkinter as ctk
from tkinter import filedialog
from CTkMessagebox import CTkMessagebox

app = ctk.CTk()
app.geometry(f'500x350+{int(app.winfo_screenwidth()/2 - 250)}+{int(app.winfo_screenheight()/2 - 175)}')
app.title('')
app.resizable(False,False)

def Canel_Setup():
    if not cancel_btn.cget('text') == 'Done':
        ask=CTkMessagebox(title='Cancel', message='Warning!\nAre You Sure Cancel?', option_1='Yes', option_2='No', icon='warning')
        if ask.get()=='Yes':
            global do_thread
            do_thread = False
            error_label.configure(text='Canceled.', text_color="#FF5959")
            progress_label.configure(text='Canceling...')
    else:
        ask=CTkMessagebox(title='question', message='Do you want to Genarate another setup?', option_1='No', option_2='Yes', icon='question')
        if ask.get()=='Yes':
            main_frame2.pack_forget()
            main_frame.pack(expand=True, fill='both')
            error_label.configure(text='')
            for widget in [Setup_Name_entry, Output_Path_entry, Source_folder_entry, Source_run_file_e]:
                widget.configure(border_color="#565B5E")
        if ask.get()=='No':
            app.destroy()
            exit()

def browse_folder_cmd(source):
    folder_path = filedialog.askdirectory(title="Select Source Folder")
    
    if folder_path:
        source.delete(0, "end")
        source.insert(0, folder_path)

def browse_fill_cmd(source):
    file_path = filedialog.askopenfilename(
        title="Select a File",
        filetypes=[("All Files", "*.*")]
    )
    
    if file_path:
        source.delete(0, "end")
        source.insert(0, file_path)

def Genarate(source_path_, setup_path_, source_main_file, stup_name_, setup_orginal_name):
    print('Startded Thread ~Genarate~')
    main_frame2.pack(expand=True, fill='both')
    source_all_files = {}
    progress_bar.set(0.1)
    for root, folders, files in os.walk(source_path_, topdown=False):
        if not do_thread:
            break
        print(f'Genarating...\\{root}')

        progress_label.configure(text='Reading Files...')
        for f in files:
            if not do_thread:
                break
            with open(os.path.join(root, f), 'rb') as read:
                source_all_files[os.path.join(root, f).replace(source_path_, '')] = base64.b64encode(read.read())
        progress_bar.set(0.4)

        progress_label.configure(text='Reading Folders...')
        for ff in folders:
            if not do_thread:
                break
            source_all_files[os.path.join(root, ff).replace(source_path_, '')] = '<Folder>'
        progress_bar.set(0.6)
    
    if do_thread:
        progress_label.configure(text='Reading Main files...')
        progress_bar.set(0.8)
        try:
            with open(os.path.join(source_main_file), 'rb') as read:
                source_all_files['@|-MAIN-FILE-|@'] = []
                source_all_files['@|-MAIN-FILE-|@'].append(setup_orginal_name)
                source_all_files['@|-MAIN-FILE-|@'].append(base64.b64encode(read.read()))
            source_all_files['@|-SETUP-NAME-|@'] = stup_name_
        except Exception as e:
            main_frame2.pack_forget()
            main_frame.pack(expand=True, fill='both')
            CTkMessagebox(title='Error', message=f'Error Source Main File:\n{e}', icon='info')
            error_label.configure(text='Error Source Main File', text_color="#FF5959")

        if not source_all_files:
            say=CTkMessagebox(title='ERROR', message='Error : The Source Folder Is Emphty', option_1='Ok', icon='warning')
            if say.get():
                main_frame2.pack_forget()
                main_frame.pack(expand=True, fill='both')
                Source_folder_entry.configure(border_color="#FF5959")
                error_label.configure(text='The Source Folder Is Emphty', text_color='#FF5959')
        else:
            progress_label.configure(text='Reading Main files...')
            progress_bar.set(0.8)
            # get type gui in to this programe...

            Type_path = f'{os.path.dirname(os.path.abspath(__file__))}//type.data'
            if os.path.exists(Type_path):
                with open(Type_path, 'rb') as file_object:
                    try:
                        progress_label.configure(text='Finishing Setup...')
                        progress_bar.set(0.9)

                        with open(setup_path_, 'wb') as f:
                            f.write(f'source_all_files = {source_all_files}\n{file_object.read().decode()}'.encode())

                        progress_label.configure(text='Completed.')
                        cancel_btn.configure(text='Done')
                        progress_bar.set(1)
                    except Exception as e:
                        ask = CTkMessagebox(title='error', message=f'error:\n{e}\nclick ok to exit', option_1="Ok", icon='error')
                        if ask.get():
                            app.destroy()
                            exit()
                            file_object.close()


            else:
                ask = CTkMessagebox(title='Cancel', message='Warning!\nThe Type.py file is missing?\nclick ok to exit', option_1="Ok", icon='warning')
                if ask.get():
                    app.destroy()
                    exit()

            #_source_all_files_ = zlib.compress(pickle.dumps(source_all_files), level=9)
            #CUSTOM_SETUP_TYPE = f'_source_all_files_ = {_source_all_files_}\n{SETUP_TYPE.decode()}'

    else:
        main_frame2.pack_forget()
        main_frame.pack(expand=True, fill='both')
        try:
            os.remove(setup_path_)
        except: pass


def Setup_Button_cmd():
    source_folder = Source_folder_entry.get()
    source_main_file = Source_run_file_e.get()
    setup_path = Output_Path_entry.get()
    setup_path_name = f'{Setup_Name_entry.get()}{setup_type_menu.get()}'
    setup_path_name_2 = f'{Setup_Name_entry.get()}_Setup{setup_type_menu.get()}'
    setup_main_orginal_name = Source_run_file_e.get().split('/')[-1]
    print(f'Main : {setup_main_orginal_name}')

    Source_folder_entry.configure(border_color="#6EFF99") if source_folder and os.path.exists(source_folder) else Source_folder_entry.configure(border_color="#FF5959")
    Source_run_file_e.configure(border_color="#6EFF99") if source_main_file and os.path.exists(source_main_file) else Source_run_file_e.configure(border_color="#FF5959")
    Output_Path_entry.configure(border_color="#6EFF99") if setup_path and os.path.exists(setup_path) else Output_Path_entry.configure(border_color="#FF5959")
    Setup_Name_entry.configure(border_color="#6EFF99") if setup_path_name!='.py' and not os.path.exists(os.path.join(setup_path, setup_path_name)) else Setup_Name_entry.configure(border_color="#FF5959")

    if Source_folder_entry.cget('border_color') == "#6EFF99" and Output_Path_entry.cget('border_color') == "#6EFF99" and Setup_Name_entry.cget('border_color') == "#6EFF99":
        error_label.configure(text='Correct Details', text_color="#6EFF99")
        ask=CTkMessagebox(title='Confirm', message='Are Yoy Sure?', option_1='Cancel', option_2='Yes', icon='info')
        if ask.get()=='Yes':
            main_frame.pack_forget()
            main_frame2.pack(expand=True, fill='both')
            global do_thread
            do_thread = True
            Genarate_t = threading.Thread(target=Genarate, daemon=True, args=(source_folder, f'{setup_path}\\{setup_path_name_2}', source_main_file, setup_path_name.replace('.py', ''), setup_main_orginal_name))
            Genarate_t.start()
    else:
        if Setup_Name_entry.cget('border_color') != "#6EFF99":
            error_label.configure(text='Invalid Setup Name', text_color="#FF5959")
        else:
            error_label.configure(text='Please Enter Details', text_color="#FF5959")

main_frame = ctk.CTkFrame(app, fg_color="#1A1A1A")
main_frame.pack(expand=True, fill='both')
main_frame.grid_columnconfigure(1, weight=1)
main_frame.grid_rowconfigure(1, weight=1)
main_frame2 = ctk.CTkFrame(app, fg_color="#1A1A1A")
main_frame2.grid_columnconfigure(1, weight=1)
main_frame2.grid_rowconfigure(1, weight=1)
main_frame2.pack_forget()
main_frame.pack(expand=True, fill='both')

# ################################################################################################################   Widgets ######################

frame = ctk.CTkFrame(main_frame, fg_color="#222222", corner_radius=10)
frame.grid(row=1, column=0, columnspan=2, sticky='nsew', pady=15, padx=20)
frame.columnconfigure(1, weight=1)
frame.grid_columnconfigure(2, weight=1)
frame2 = ctk.CTkFrame(main_frame2, fg_color="#222222", corner_radius=10)
frame2.grid(row=1, column=0, columnspan=2, sticky='nsew', pady=15, padx=20)
frame2.columnconfigure(1, weight=1)

l_logo = ctk.CTkLabel(main_frame, text='SetupGen', text_color="#ffffff", font=('', 35))
l_logo.grid(row=0, column=0,padx=30, pady=5)
l_logo2 = ctk.CTkLabel(main_frame2, text='SetupGen', text_color="#ffffff", font=('', 35))
l_logo2.grid(row=0, column=0,padx=30, pady=5)

s_empty_l = ctk.CTkLabel(frame, text='\n')
s_empty_l.grid(row=0, column=0)
Source_folder_l = ctk.CTkLabel(frame, text='  Source Folder:', text_color='white')
Source_folder_l.grid(row=1, column=0, pady=12, padx=15)
Source_folder_entry = ctk.CTkEntry(frame, placeholder_text='Select the folder with your files...', width=220, border_width=1)
Source_folder_entry.grid(row=1, column=1)
Source_folder_browse = ctk.CTkButton(frame, text='Browse', width=30, height=27, command=lambda : browse_folder_cmd(Source_folder_entry))
Source_folder_browse.grid(row=1, column=2)
Source_folder_entry.configure(border_color="#565B5E")

Source_run_file = ctk.CTkLabel(frame, text='  Source main file:', text_color='white')
Source_run_file.grid(row=2, column=0, padx=15)
Source_run_file_e = ctk.CTkEntry(frame, placeholder_text='Select the main file', width=220, border_width=1)
Source_run_file_e.grid(row=2, column=1)
Source_run_file_browse = ctk.CTkButton(frame, text='Browse', width=30, height=27, command=lambda : browse_fill_cmd(Source_run_file_e))
Source_run_file_browse.grid(row=2, column=2)

Output_Path_l = ctk.CTkLabel(frame, text='Output Path:', text_color='white')
Output_Path_l.grid(row=3, column=0, padx=15, pady=12)
Output_Path_entry = ctk.CTkEntry(frame, placeholder_text='Select where to save the setup...', width=220, border_width=1)
Output_Path_entry.grid(row=3, column=1)
Output_Path_browse = ctk.CTkButton(frame, text='Browse', width=30, height=27, command=lambda : browse_folder_cmd(Output_Path_entry))
Output_Path_browse.grid(row=3, column=2)

Setup_Name_l = ctk.CTkLabel(frame, text='  Setup Name:', text_color='white')
Setup_Name_l.grid(row=4, column=0, padx=15)
Setup_Name_entry = ctk.CTkEntry(frame, placeholder_text='Enter setup name (e.g. Setup)...', width=220, border_width=1)
Setup_Name_entry.grid(row=4, column=1)
setup_type_menu = ctk.CTkOptionMenu(
    frame,
    values=[".py"],
    width=30,
    fg_color="#343638",
    button_color="#343638", 
    button_hover_color="#404244",
    text_color="white",
    dropdown_fg_color="#343638",
    dropdown_hover_color="#1f6aa5",
    dropdown_text_color="white"
)
setup_type_menu.grid(row=4, column=2)

error_label = ctk.CTkLabel(frame, text='')
error_label.grid(row=5, column=0, columnspan=3)
Setup_Button = ctk.CTkButton(frame, text='Generate Setup', width=300, font=('', 20, 'bold'), command=Setup_Button_cmd)
Setup_Button.grid(row=6, column=0, columnspan=3, pady=5)

_Name_l = ctk.CTkLabel(frame2, text='Genarating Setup', text_color='white', font=('', 25))
_Name_l.grid(row=0, column=0, padx=15, columnspan=2, pady=10)

progress_bar = ctk.CTkProgressBar(frame2, height=40)
progress_bar.grid(row=1, column=0, sticky='nsew', pady=30, columnspan=2, padx=30)
progress_bar.set(0.0)

progress_label = ctk.CTkLabel(frame2, text='Genarate Starting...')
progress_label.grid(row=2, column=0, sticky='nsew', columnspan=2)

cancel_btn = ctk.CTkButton(frame2, text='Cancel', corner_radius=20, height=30, command=Canel_Setup, hover_color='#FF5959')
cancel_btn.grid(row=3, column=0, sticky='nsew', columnspan=2, padx=100, pady=20)

# Dev : H.M.Vimitha Sulagina...
# GitHub : https://github.com/VimithaProCoding

app.mainloop()