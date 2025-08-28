from tkinter import *
from mydb import Database
from tkinter import messagebox
from myapi import API


class NLPApp:
    
    
    def __init__(self):
        
        #create database object
        self.dbo = Database()
        self.apio = API()
        
        # login ka gui load karna
        self.root=Tk()
        self.root.title('NLPApp')
        self.root.iconbitmap('resources/favicon.ico')
        self.root.geometry('350x600')
        self.root.configure(bg='#121212')
        
        self.login_gui()
        
        self.root.mainloop()
        
    def login_gui(self):
        
        self.clear()
        
        
        heading = Label(self.root, text='NLPApp', bg='#121212', fg='white')
        heading.pack(pady=(30,30))
        heading.configure(font=('verdana', 24, 'bold'))
        
        
        label1 = Label(self.root, text='Enter Email')
        label1.pack(pady=(10,10))
        
        self.email_input = Entry(self.root, width=50)
        self.email_input.pack(pady=(10,10), ipady=5)
        
        
        label2 = Label(self.root, text='Enter password')
        label2.pack(pady=(10,10))
        
        self.password_input = Entry(self.root, width=50,show='*')
        self.password_input.pack(pady=(10,10), ipady=5)
        
        login_btn = Button(self.root, text = 'Login',width=30,height=2,command = self.perform_login)
        login_btn.pack(pady=(20,10),  ipady=5)
        
        label3 = Label(self.root, text='Not a member')
        label3.pack(pady=(20,10))
        
        redirect_btn = Button(self.root, text = 'Register Now',width=20,height=2 , command=self.register_gui)
        redirect_btn.pack(pady=(20,10),  ipady=5)
        
        
    def register_gui(self):
        self.clear()
        
        heading = Label(self.root, text='NLPApp', bg='#121212', fg='white')
        heading.pack(pady=(30,30))
        heading.configure(font=('verdana', 24, 'bold'))
        
        
        label0 = Label(self.root, text='Enter name')
        label0.pack(pady=(10,10))
        
        self.name_input = Entry(self.root, width=50)
        self.name_input.pack(pady=(10,10), ipady=5)
        
        
        label2 = Label(self.root, text='Enter Email')
        label2.pack(pady=(10,10))
        
        self.email_input = Entry(self.root, width=50)
        self.email_input.pack(pady=(10,10), ipady=5)
        
        label2 = Label(self.root, text='Enter password')
        label2.pack(pady=(10,10))
        
        self.password_input = Entry(self.root, width=50,show='*')
        self.password_input.pack(pady=(10,10), ipady=5)
        
        register_btn = Button(self.root, text = 'Register ',width=30,height=2 ,command=self.perform_registration)
        register_btn.pack(pady=(20,10),  ipady=5)
        
        label3 = Label(self.root, text='Already a member')
        label3.pack(pady=(20,10))
        
        redirect_btn = Button(self.root, text = 'Login Now',width=20,height=2 , command=self.login_gui)
        redirect_btn.pack(pady=(20,10),  ipady=5)
        
        # clear the existing gui
    def clear(self):
        for i in self.root.pack_slaves():
            i.destroy()
            
    def perform_registration(self):
        #fetch data from the gui
        name = self.name_input.get()
        email = self.email_input.get()
        password = self.password_input.get()
        
        response = self.dbo.add_data(name,email,password)
        
        if response:
            messagebox.showinfo('Success', 'Registration Successful, you can login now')
            self.login_gui()
        else:
            messagebox.showerror('Error', 'Email already exists')
            
    def perform_login(self):
        email = self.email_input.get()
        password = self.password_input.get()
        
        response = self.dbo.search(email,password)
        
        if response :
            messagebox.showinfo('Success', 'Login Successful')
            self.home_gui()
        else:
            messagebox.showerror('Error', 'Invalid details')
            
    def home_gui(self):
        self.clear()
        
        heading = Label(self.root, text='Welcome to NLPApp', bg='#121212', fg='white')
        heading.pack(pady=(30,30))
        heading.configure(font=('verdana', 24, 'bold'))
        
        summarization_btn = Button(self.root, text = 'Summarization',width=20,height=2 , command=self.summarization_gui)
        summarization_btn.pack(pady=(20,10),  ipady=5)
        
        emotion_btn = Button(self.root, text = 'Emotion Analysis',width=20,height=2 , command=self.emotion_gui)
        emotion_btn.pack(pady=(20,10),  ipady=5)
        
        ner_btn = Button(self.root, text = 'Name Entity Recognition',width=20,height=2 , command=self.ner_gui)
        ner_btn.pack(pady=(20,10),  ipady=5)
        
        code_btn = Button(self.root, text = 'Code Generation',width=20,height=2 , command=self.code_gui)
        code_btn.pack(pady=(20,10),  ipady=5)
        
        logout_btn = Button(self.root, text = 'Logout',width=20,height=2 , command=self.login_gui)
        logout_btn.pack(pady=(20,10),  ipady=5)
        
    def summarization_gui(self):
        self.clear()
        
        heading = Label(self.root, text='Summarization', bg='#121212', fg='white')
        heading.pack(pady=(30,30))
        heading.configure(font=('verdana', 24, 'bold'))
        
        label1 = Label(self.root, text='Enter Text')
        label1.pack(pady=(10,10))
        
        self.summarization_input = Text(self.root, width=40,height=10)
        self.summarization_input.pack(pady=(10,10))
        
        summarization_btn = Button(self.root, text = 'Summarization ' , command=self.do_summarization_analysis)
        summarization_btn.pack(pady=(20,10),  ipady=5)
        
        self.summarization_result = Label(self.root, text='', bg='#121212', fg='white')
        self.summarization_result.pack(pady=(10,10))
        self.summarization_result.configure(font=('verdana', 12))
        
        goback_btn = Button(self.root, text = 'Go Back',width=20,height=2 , command=self.home_gui)
        goback_btn.pack(pady=(20,10),  ipady=5)
        
      
      
    def emotion_gui(self):
        self.clear()
        
        heading = Label(self.root, text='Emotion Analysis', bg='#121212', fg='white')
        heading.pack(pady=(30,30))
        heading.configure(font=('verdana', 24, 'bold'))
        
        label1 = Label(self.root, text='Enter Text')
        label1.pack(pady=(10,10))
        
        self.emotion_input = Text(self.root, width=40,height=10)
        self.emotion_input.pack(pady=(10,10))
        
        emotion_btn = Button(self.root, text = 'Emotion analysis' , command=self.do_emotion_analysis)
        emotion_btn.pack(pady=(20,10),  ipady=5)
        
        self.emotion_result = Label(self.root, text='', bg='#121212', fg='white')
        self.emotion_result.pack(pady=(10,10))
        self.emotion_result.configure(font=('verdana', 12))
        
        goback_btn = Button(self.root, text = 'Go Back',width=20,height=2 , command=self.home_gui)
        goback_btn.pack(pady=(20,10),  ipady=5)
        
        
    def ner_gui(self):
        self.clear()
        
        heading = Label(self.root, text='Name Entity Recognition', bg='#121212', fg='white')
        heading.pack(pady=(30,30))
        heading.configure(font=('verdana', 24, 'bold'))
        
        label1 = Label(self.root, text='Enter Text')
        label1.pack(pady=(10,10))
        
        self.ner_input = Text(self.root, width=40,height=10)
        self.ner_input.pack(pady=(10,10))
        
        ner_btn = Button(self.root, text = 'NER analysis' , command=self.do_ner_analysis)
        ner_btn.pack(pady=(20,10),  ipady=5)
        
        self.ner_result = Label(self.root, text='', bg='#121212', fg='white')
        self.ner_result.pack(pady=(10,10))
        self.ner_result.configure(font=('verdana', 12))
        
        goback_btn = Button(self.root, text = 'Go Back',width=20,height=2 , command=self.home_gui)
        goback_btn.pack(pady=(20,10),  ipady=5)
        
        
    def code_gui(self):
        self.clear()
        
        heading = Label(self.root, text='Code Generation', bg='#121212', fg='white')
        heading.pack(pady=(30,30))
        heading.configure(font=('verdana', 24, 'bold'))
        
        label1 = Label(self.root, text='Enter Text')
        label1.pack(pady=(10,10))
        
        self.code_input = Text(self.root, width=40,height=10)
        self.code_input.pack(pady=(10,10))
        
        code_btn = Button(self.root, text = 'Code Generation' , command=self.do_code_analysis)
        code_btn.pack(pady=(20,10),  ipady=5)
        
        self.code_result = Label(self.root, text='', bg='#121212', fg='white')
        self.code_result.pack(pady=(10,10))
        self.code_result.configure(font=('verdana', 12))
        
        goback_btn = Button(self.root, text = 'Go Back',width=20,height=2 , command=self.home_gui)
        goback_btn.pack(pady=(20,10),  ipady=5)
        
        
    def do_emotion_analysis(self):
        
      text = self.emotion_input.get("1.0", "end-1c")  # Fix this line
      result = self.apio.emotion_analysis(text)       # Already fixed
      print(result)
      self.emotion_result['text'] = result
      
    def do_summarization_analysis(self):
      text = self.summarization_input.get("1.0", "end-1c")
      result = self.apio.summarization_analysis(text)  
   


      
    def do_ner_analysis(self):
      text = self.ner_input.get("1.0", "end-1c")  # Fix this line
      result = self.apio.ner_analysis(text)       # Already fixed       
      print(result)
      self.ner_result['text'] = result
      
    def do_code_analysis(self):
      text = self.code_input.get("1.0", "end-1c")  # Fix this line
      result = self.apio.code_analysis(text)       # Already fixed      
      print(result)
      self.code_result['text'] = result

        
         
        
        
        
        
nlp = NLPApp()
        

