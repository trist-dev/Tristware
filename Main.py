import tkinter as tk
from pathlib import Path
import warnings
from PIL import Image, ImageTk

script_dir = Path(__file__).parent
icon_path = script_dir / "Media" / "icon-Photoroom.png"

class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Tristware")
        self.state("zoomed")
        self.iconimage = tk.PhotoImage(file=str(icon_path))
        self.iconphoto(False,self.iconimage)
        self.load_topbar()
        self.load_mainpage()

    def load_page(self,page,event=None):
        if page == "Home":
            self.current_page.destroy()
            self.load_mainpage()
        elif page == "Projects":
            self.current_page.destroy()
            self.load_projectpage()
        elif page == "About":
            self.current_page.destroy()
            self.load_aboutpage()
        elif page == "Contact":
            self.current_page.destroy()
            self.load_contactpage()
        else:
            warnings.warn("Invalid page identifier given.")
        print(f"Current page: {page}")

    def load_topbar(self):
        self.FRAME_topbar = tk.Frame(self, bg="#52a0ff")
        self.FRAME_topbar.place(
            relx=0.0, rely=0.0, 
            relwidth=1.0, relheight=0.15  # Topbar takes up 100% width and 15% height (relheight=0.15)
            )
        self.FRAME_titlebar = tk.Frame(self.FRAME_topbar, bg="#52a0ff")
        self.FRAME_titlebar.place(relx=0.0, rely=0.0, relwidth=1.0, relheight=0.55)
        
        self.LABEL_title = tk.Label(self.FRAME_titlebar, text="TRISTWARE", bg="#52a0ff", fg="White", font=("Gothic", 35, "bold"))
        self.LABEL_title.place(relx=0.01, rely=0.1)

        self.FRAME_buttonbar = tk.Frame(self.FRAME_topbar, bg="#52a0ff")
        self.FRAME_buttonbar.place(relx=0.0, rely=0.55, relwidth=1.0, relheight=0.40)
        
        self.BUTTON_home = tk.Button(self.FRAME_buttonbar, text="Home", bg="#0073ff", fg="White", relief="groove")
        self.BUTTON_projects = tk.Button(self.FRAME_buttonbar, text="Projects", bg="#0073ff", fg="White", relief="groove")
        self.BUTTON_about = tk.Button(self.FRAME_buttonbar, text="About Me", bg="#0073ff", fg="White", relief="groove")
        self.BUTTON_contact = tk.Button(self.FRAME_buttonbar, text="Contact Me", bg="#0073ff", fg="White", relief="groove")

        self.BUTTON_home.place(relx=0.01, rely=0.0, relwidth=0.15, relheight=0.9)
        self.BUTTON_projects.place(relx=0.17, rely=0.0, relwidth=0.15, relheight=0.9)
        self.BUTTON_about.place(relx=0.33, rely=0.0, relwidth=0.15, relheight=0.9) 
        self.BUTTON_contact.place(relx=0.49, rely=0.0, relwidth=0.15, relheight=0.9) 

        self.BUTTON_home.bind('<Button-1>',lambda e: self.load_page("Home", e))
        self.BUTTON_about.bind('<Button-1>',lambda e: self.load_page("About", e))
        self.BUTTON_projects.bind('<Button-1>',lambda e: self.load_page("Projects", e))
        self.BUTTON_contact.bind('<Button-1>',lambda e: self.load_page("Contact", e))

    def load_mainpage(self):
        self.FRAME_main = tk.Frame(self,bg="#cee4ff")
        self.FRAME_main.place(
                relx=0, rely=0.15, # position cords
                relwidth=1, relheight=.85, #size
                # anchor="center"
            )
        self.current_page = self.FRAME_main
        self.LABEL_hometitle = tk.Label(
            self.FRAME_main, 
            text="Welcome!",
            font=(
                "Helvetica",
                35,
                "bold",
                ),
            bg="#cee4ff",
            fg="#00377a"
        )
        
        self.LABEL_homeinfo = tk.Label(
            self.FRAME_main,
            text="This tab will contain new information about Tristware.",
            font=(
                "Helvetica",
                20,
                "bold"
                ),
            bg="#cee4ff",
            fg="#307ddb"
        )
        self.LABEL_hometitle.place(relx=0.1, rely=0.01)
        self.LABEL_homeinfo.place(relx=0.1, rely=0.1)

    def load_projectpage(self):
        self.FRAME_projectmain = tk.Frame(self,bg="#cee4ff")
        self.FRAME_projectmain.place(
                relx=0, rely=0.15, # position cords
                relwidth=1, relheight=.85, #size
                # anchor="center"
            )
        self.current_page = self.FRAME_projectmain
        self.LABEL_projecttitle = tk.Label(
            self.FRAME_projectmain, 
            text="Projects",
            font=(
                "Helvetica",
                35,
                "bold",
                ),
            bg="#cee4ff",
            fg="#00377a"
        )
        self.LABEL_projectinfo = tk.Label(
            self.FRAME_projectmain,
            text="This is the first real project I've ever made. It was made solely with the Tkinter library.",
            font=(
                "Helvetica",
                20,
                "bold"
                ),
            bg="#cee4ff",
            fg="#307ddb"
        )
        self.LABEL_projecttitle.place(relx=0.01, rely=0.01)
        self.LABEL_projectinfo.place(relx=0.01, rely=0.1)

    def load_aboutpage(self):
        self.FRAME_aboutmain = tk.Frame(self,bg="#cee4ff")
        self.FRAME_aboutmain.place(
                relx=0, rely=0.15, # position cords
                relwidth=1, relheight=.85, #size
                # anchor="center"
            )
        self.current_page = self.FRAME_aboutmain
        self.LABEL_abouttitle = tk.Label(
            self.FRAME_aboutmain, 
            text="About me",
            font=(
                "Helvetica",
                35,
                "bold",
                ),
            bg="#cee4ff",
            fg="#00377a"
        )
        self.LABEL_aboutinfo = tk.Label(
            self.FRAME_aboutmain,
            text="I'm just a guy who enjoys programming.",
            font=(
                "Helvetica",
                20,
                "bold"
                ),
            bg="#cee4ff",
            fg="#307ddb"
        )
        self.LABEL_abouttitle.place(relx=0.01, rely=0.01)
        self.LABEL_aboutinfo.place(relx=0.01, rely=0.1)



    def load_contactpage(self):
        self.FRAME_ContactMain = tk.Frame(self, bg="#cee4ff")
        self.FRAME_ContactMain.place(
                relx=0, rely=0.15, # position cords
                relwidth=1, relheight=.85, #size
                # anchor="center"
            )
        self.current_page = self.FRAME_ContactMain
        self.LABEL_ContactTitle = tk.Label(
            self.FRAME_ContactMain,
            text="Social Links",
            font=(
                "Helvetica",
                35,
                "bold",
                "underline"
                ),
            bg="#cee4ff",
            fg="#00377a"
        )
        self.LABEL_GitHubUser = tk.Label(
            self.FRAME_ContactMain,
            text="Github: trist-dev",
            font=(
                "Helvetica",
                20,
                "bold"
                ),
            bg="#cee4ff",
            fg="#307ddb"
        )
        self.LABEL_DiscordUser = tk.Label(
            self.FRAME_ContactMain,
            text="Discord: _______",
            font=(
                "Helvetica",
                20,
                "bold"
                ),
            bg="#cee4ff",
            fg="#307ddb"
        )

        self.LABEL_ContactTitle.place(relx=0.5, rely=0.3, anchor="center")
        self.LABEL_GitHubUser.place(relx=0.4, rely=0.35)
        self.LABEL_DiscordUser.place(relx=0.4, rely=0.4)


if __name__ == "__main__":
    app = MainWindow()
    app.mainloop()
