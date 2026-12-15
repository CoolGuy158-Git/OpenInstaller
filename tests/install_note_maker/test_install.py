from main import install_gui
import tkinter as tk

readme = """
Note Maker
Yet Another Note Maker App

For the casual users

What is Note Maker

Very generic name I know,

But note maker is FAR from generic!

It employs a state of the art heuristic technology,
this means, no AI was implemented in the making of your notes,
no giant LLM feeding off your teacher's .txt, just python,
and a bunch of conditionals.

Why you should try it

Are you a privacy conscious student?

Do you wonder what those big tech are doing to the notes I sent them?

If so you're in luck! As I have said a billion times,
Note Maker uses NO AI!!!

Simply paste in your notes, and it outputs bullets...
Bullets as in like the notes bullets ifykyk,
And even categorizes it into subjects, using state of the art
800+ LINES PYTHON LIST!!!

So what are you waiting for?

Don't fail miserably,

Fail fashionably with Note Maker, TODAY!

Donate

Buy me a coffee to fuel my study sesh!

For developers

What

Note Maker is heuristic based Note tool,

It finds nouns (via a huge list of nouns see: core/noun.txt)

And finds which sentence it belongs in and uses that as the explanation.

It also identifies key-words (see: core/subject_class.nm)

And uses that as the title.

Example

"The mitochondria is the powerhouse of the cell, it is involved
in cellular respiration the process of generating ATP, ATP is
the molecules cells use to store energy."

Expected output:

biology

-mitochondria : the mitochondria is the powerhouse of the cell
-cellular respiration : it is involved in cellular respiration the process of generating atp
-atp : atp is the molecules cells use to store energy

(Note: This is assuming you kept all the default formatting settings, see: core/settings.nm)

Contributions

Contributions are HIGHLY appreciated.

Bug reports, PR, anything is great!

What you can contribute:

Improve the GUI
Add more nouns
Add more subject class
Fix bugs
Add more themes

Credits

Creator: CoolGuy158

Buy me a coffee so I can study: Kofi

Share it to others: Itch

Themes: CTkThemesPack

Notes

Click enter twice to submit your pasted thing

The terminal may appear during run, don't be afraid of it, it's just being transparent.

To change appearance and other options, go to core/settings.nm

When making notes for text that aren't in the field of science or math, toggle False "remove_nonspecific" in settings.
"""
description = "Note Maker is a privacy-focused note-making tool that uses Python-based heuristics, not AI, to turn your notes into organized bullet points. It also automatically categorizes notes by subject using predefined word lists and conditional logic."
root = tk.Tk()
root.withdraw()
install_gui(root, name="Note-Maker", icon_path="icon.ico", app_license="GPLv3.0", readme=readme, description=description, git_path="https://github.com/CoolGuy158-Git/Note-Maker", app_version="1.0.0", obliterate_root=True)
root.mainloop()