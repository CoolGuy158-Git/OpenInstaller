"""
Open-Installer main.py
"""

from logger.logger import log

log("Importing dependencies...")
from pathlib import Path
import tkinter as tk
from tkinter import filedialog
import os
import subprocess
import requests
import time
import tkinterweb
import markdown


project_dir = Path(__file__).resolve().parent
info_file = project_dir / "core" / "OpenInstaller.info"

with open(info_file, "r", encoding="utf-8") as f:
    for line in f:
        if line.startswith("version"):
            version = line.split("= ")[1]
log(f"OpenInstaller version: {version}")
def install_gui(root, name:str, icon_path:str, description:str, app_license:str, readme:str, git_path:str, app_version:str,run_at_start=False, run_command=None, obliterate_root=False, backup_save=None):
    """
    :param root: Tkinter root window, ADVISED: Make it withdraw after creation
    :param name: Name of your app
    :param icon_path: Path to your .ico file
    :param description: Description of your app, preferably 2-3 sentences
    :param app_license: Program's license (Simply put something like 'GPLv3.0' not the entire description of the license)
    :param readme: Can be as long as you want idc, I decided to place README instead of TOS cuz yk, it's meant for opensource programs
    :param git_path: URL to your git repository/release file
    :param app_version: Version of your app eg '1.0.0'
    :param run_at_start: Set to True or False if you want the program to run at start NOTE: You have to somehow find out where the user saved it, and launch it from there
    :param run_command: Command to run your app
    :param obliterate_root: Set to True if you want root to be destroyed after the program runs
    :param backup_save: Path to where to save IN CASE the user hits "x" when  choosing where to save, by default None (if you trust your users, tho if select nothing it will crash) But I recommend changing it to a real dir (So that it wont crash if they select none)
    :return: Usually None, but sometimes it outputs error messages (if encountered)
    """
    try:
        log(f"Installing {name}")
        installer_toplevel = tk.Toplevel(root)
        installer_toplevel.title(f"OpenInstaller v{version} | {name} v{app_version}")
        installer_toplevel.geometry("500x450")
        installer_toplevel.iconbitmap(icon_path)
        installer_toplevel.config(bg="#1d1d26", relief="sunken", borderwidth=10)
        installer_toplevel.resizable(False, False)
        part = 0
        def change_parts(add):
            nonlocal part

            if add < 0 and part == 0:
                part = part
            elif add < 0 and part == 3:
                part = part + add
                continue_btn.configure(text="continue", command=lambda:change_parts(1))
            else:
                part = part + add
            parts(part)
        perma_place = tk.Frame(installer_toplevel, bg="#2c2c3b", borderwidth=6, relief="ridge")
        perma_place.pack(fill="x", side="bottom", padx=5, pady=5)
        info_zone = tk.Frame(installer_toplevel, bg="#1d1d26", borderwidth=6, relief="ridge")
        info_zone.pack(fill="both", side="top", padx=5, pady=5, expand=True)
        continue_btn = tk.Button(perma_place, text="continue", command=lambda:change_parts(1), font=("Segoe UI Variable", 10, "bold"), bg="#453e57", fg="#ceced7")
        continue_btn.pack(side="right", padx=40, pady=5)
        back_button = tk.Button(perma_place, text="back", command=lambda: change_parts(-1), font=("Segoe UI Variable", 10, "bold"), bg="#453e57", fg="#ceced7")
        back_button.pack(side="left", padx=40, pady=5)
        save_to = ""

        def parts(part):
            nonlocal save_to
            for widget in info_zone.winfo_children():
                widget.destroy()

            def update_descritpion(text: str,clear: bool = False):  # Made this func because I needed to yk place logs for the progress in the description during install
                if clear:
                    description_label.config(text="")
                og_text = description_label.cget("text") # Get the existing text
                description_label.config(text=og_text+text+"\n") # And then just combine it with new
                installer_toplevel.update()
            installer_toplevel.update()
            if part == 0:
                name_label = tk.Label(info_zone, text=name, font=("Segoe UI Variable", 40, "bold"), background="#242433", fg="#ffffff", relief="ridge", borderwidth=2, justify="center")
                name_label.pack(side="top", padx=5, pady=5)
                description_label = tk.Label(info_zone, text=description + f"\n\nLicense: {app_license}", font=("Arial", 15),background="#242433", fg="#c8bb92", relief="ridge", borderwidth=2, justify="left", wraplength=400)
                description_label.pack(side="top", padx=5, pady=5)
            elif part == 1:
                og_html = f'<body style="background-color:#242433; color:#c8bb92;">{markdown.markdown(readme)}</body>'
                readme_text = tkinterweb.HtmlFrame(info_zone, vertical_scrollbar=False, horizontal_scrollbar=False)
                readme_text.pack(side="left", fill="both", expand=True, padx=5, pady=5)
                html = og_html
                deleted_sect = []
                del_amnt = 0
                def scroll(amount_to_scroll: int): # Yes I implemented scrolling myself, because apparently I didn't lke TkinterWeb's scroller color (It doesn't fit well)
                    nonlocal og_html, scrolled_times, deleted_sect, del_amnt
                    lines = og_html.splitlines()
                    if amount_to_scroll > 0:
                        for _ in range(amount_to_scroll):
                            if not lines:
                                break
                            if len(lines) < del_amnt:
                              break
                            del_amnt = del_amnt + 1
                            deleted_sect.append(lines.pop(0))
                    else:
                        for _ in range(abs(amount_to_scroll)):
                            if not deleted_sect:
                                break
                            del_amnt -= 1
                            lines.insert(0, deleted_sect.pop())
                    og_html = "\n".join(lines)
                    readme_text.load_html(f'<body style="background-color:#242433; color:#c8bb92;">{og_html}</body>')
                readme_text.load_html(html)

                scrolled_times = 0

                def on_scroll(event):
                    nonlocal scrolled_times
                    scrolled_times += 1
                    scroll(int((event.delta / 120) * -1))

                readme_text.bind_all("<MouseWheel>", on_scroll)
            elif part == 2:
                name_label = tk.Label(info_zone, text=name, font=("Segoe UI Variable", 40, "bold"), background="#242433", fg="#ffffff", relief="ridge", borderwidth=2, justify="center")
                name_label.pack(side="top", padx=5, pady=5)
                description_label = tk.Label(info_zone, text=description + f"\n\nLicense: {app_license}", font=("Arial", 15), background="#242433", fg="#c8bb92", relief="ridge", borderwidth=2, justify="left", wraplength=400)
                description_label.pack(side="top", padx=5, pady=5)
                save_label = tk.Label(info_zone, text=f"Please select where to save", font=("Arial", 10), background="#242433", fg="#c8bb92", relief="ridge", borderwidth=2, justify="left", wraplength=400)
                save_label.pack(side="top", padx=5, pady=5)
                save_to = filedialog.askdirectory(title=f"OpenInstaller v{version}, save: {name} v{app_version}")
                if save_to == "":
                    save_to = backup_save
                clone_destination = os.path.join(save_to, name)
                save_label.config(text=f"Saving to: {clone_destination}")
            elif part == 3:
                def install():
                    popup = tk.Toplevel(installer_toplevel)
                    popup.attributes("-topmost", True)
                    popup.attributes("-fullscreen", True)
                    popup.resizable(False, False)
                    popup.focus_set()
                    popup.configure(background="black")
                    popup.attributes("-alpha", 0.5)
                    popup.update()
                    clone_destination_version_two = os.path.join(save_to, name)
                    os.makedirs(clone_destination_version_two, exist_ok=True)
                    if not "/archive/refs/tags/" in git_path: # This is on every git release file sooo, I'll be lazy and just check for it
                        log(f"Cloning repo: {git_path} to {clone_destination_version_two}")
                        update_descritpion(clear=True, text=f"Cloning repo: {git_path} to {clone_destination_version_two}")
                        result = os.system(f'git clone "{git_path}" "{clone_destination_version_two}"')
                        log("DONE")
                        update_descritpion("DONE")
                    else: # TODO: Hmm perhaps I can add a simple check if the thing has already been installed but the user just want's to install it elsewhere, instead of going online again, why not just copy that file/folder's contents.
                        log(f"Requesting: {git_path}")
                        update_descritpion(clear=True, text=f"Requesting: {git_path}")
                        requests_output = requests.get(git_path) # Do this so that whatever tf the dev is trying to get us to download is downloaded
                        if requests_output.status_code == 200:
                            log(f"Request query successful")
                            update_descritpion("Request query successful")
                            result = 0
                            content = requests_output.content
                            filename = git_path.split("/")[-1]
                            log(f"Making file: {filename}")
                            log(f"Making file: {filename}")
                            with open(os.path.join(clone_destination_version_two, filename), "wb") as write_to:
                                write_to.write(content) # Now write it to the destination path using the filename of last part of the url
                            log("DONE")
                            update_descritpion("DONE")
                        else:
                            result = 1
                            log("DONE")
                            update_descritpion("DONE")
                    if result != 0: # Check if successful
                        url_label.config(text="Installation failed! Check logs")
                        log(result)
                        popup.destroy()
                    elif run_at_start:
                        subprocess.Popen(run_command, cwd=clone_destination_version_two, shell=True)
                        popup.destroy()
                        url_label.config(text=f"Done! Check: {clone_destination_version_two}")
                        for widgeter in installer_toplevel.winfo_children():
                            widgeter.destroy()
                        installer_toplevel.destroy()
                        if obliterate_root:
                            root.destroy()
                    else:
                        time.sleep(1) # Just wait a bit so that the user can look at whatever tf the logs put out, ik this blocks tkinter sht, but that's the point XD
                        popup.destroy()
                        url_label.config(text=f"Done! Check: {clone_destination_version_two}")
                        back_button.destroy()
                        continue_btn.configure(text="Done", command=lambda:(installer_toplevel.destroy(), root.destroy() if obliterate_root else None))
                        description_label.config(text=description + f"\n\nInstallation powered by: OpenInstaller v{version}")
                name_label = tk.Label(info_zone, text=name, font=("Segoe UI Variable", 40, "bold"), background="#242433", fg="#ffffff", relief="ridge", borderwidth=2, justify="center")
                name_label.pack(side="top", padx=5, pady=5)
                description_label = tk.Label(info_zone, text=description + f"\n\nLicense: {app_license}", font=("Arial", 15), background="#242433", fg="#c8bb92", relief="ridge", borderwidth=2, justify="left", wraplength=400)
                description_label.pack(side="top", padx=5, pady=5)
                url_label = tk.Label(info_zone, text=f"Git URL: {git_path}", font=("Arial", 10), background="#242433", fg="#c8bb92", relief="ridge", borderwidth=2, justify="left", wraplength=400)
                url_label.pack(side="top", padx=5, pady=5)
                continue_btn.config(text="Install?", command=lambda:install(), activebackground="#453e57")
        parts(part)
    except Exception as e:
        try:
            installer_toplevel.destroy() # I do this cuz sometime the toplevel is already destroyed
        except:
            pass
        log(f"Failed to install {name}: {e}")
        return f"Failed to install {name}", e
