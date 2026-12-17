# OpenInstaller
<small>*Open-source installer made for Open-source projects*</small>

---

## What

OpenInstaller is a simple installer I developed.
It's made specifically for **Open-source** projects hosted on GitHub and other **Git** hosters.

What it does is simple; 
It describes the program, and shows the README as well as the License.

It then lets the user pick where to install the program, and it places the cloned repository there.

### The problem it's trying to solve

It's mostly made for my **specific** problem:

I want a GUI based installer for my apps that are,

- Simple to use
- Simple to implement (Even if there's little customization, besides you can just change [main's](main.py) source code XD)
- Still looks **SOMEWHAT** good
- And feels **SOMEWHAT** professional (This is done by showing the README and describing the app and blah blah)

---

## How to use

OpenInstaller has 1 command (With sooo many args ofc).

It's tkinter based that's why you need to have a root window first (Tho I do recommend withdrawing and setting ```obliterate_root``` to ```True``` it or smth)

Parameters:
```txt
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
```

Example call ([test](tests/install_note_maker/test_install.py)):
```txt
install_gui(root, name="Note-Maker", icon_path="icon.ico", app_license="GPLv3.0", readme=readme, description=description, git_path="https://github.com/CoolGuy158-Git/Note-Maker/archive/refs/tags/v1.0.0.zip", app_version="1.0.0", obliterate_root=True)
```

---

## TODO (You can contribute these also!!!)


- [ ] **EASY** Add cute mascots or smth
- [x] **MEDIUM** Support markdown when showing the README
- [ ] **MEDIUM** Add customizations (e.g. themes, opacity, etc.)
- [x] **HARD** Add support to Releases (Like GitHub releases zip etc.)
- [ ] **HARD** If user doesn't have Git... Install it (We have to assume user doesn't have WinGet and chocolatey also... Because I don't, and what about Linux users???)

---

## Notes

- Yes there's little customizability and options, but that's kinda by design, I mean I just wanted something I could reuse across many projects so yea.
- I'm not sure if it works on Linux, but ehh, if you use Linux, there's like a 99% chance you know how to use Git anyway
