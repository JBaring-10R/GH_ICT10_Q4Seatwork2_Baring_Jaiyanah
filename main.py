from pyscript import document  # type: ignore

class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        return f"ʜɪ ᵎᵎ ɪ'ᴍ {self.name} ꜰʀᴏᴍ {self.section}. ᴍʏ ꜰᴀᴠᴏʀɪᴛᴇ ꜱᴜʙᴊᴇᴄᴛ ɪꜱ {self.favorite_subject}."

classmates_list = [
    Classmate("ʟᴀᴜʀᴇɴ ᴠɪʟʟᴀꜰᴜᴇʀᴛᴇ", "ʀᴜʙʏ", "ꜱᴏᴄɪᴀʟ ꜱᴛᴜᴅɪᴇꜱ"),
    Classmate("ᴄᴇʀɪɴɴᴇ ᴏʟᴍᴇᴅᴏ", "ʀᴜʙʏ", "ᴘᴇ"),
    Classmate("ᴀɪꜱʜᴀ ʟᴇᴅᴇꜱᴍᴀ", "ʀᴜʙʏ", "ꜱᴄɪᴇɴᴄᴇ"),
    Classmate("ꜱʜᴀʟᴀɴɪᴇ ɢᴀʀᴀʙɪʟᴇꜱ", "ʀᴜʙʏ", "ᴍᴜꜱɪᴄ ᴀɴᴅ ᴀʀᴛꜱ"),
    Classmate("ᴀᴍᴀɴᴅᴀ ʏᴀᴏ", "ʀᴜʙʏ", "ꜱᴄɪᴇɴᴄᴇ")
]

def display_all():
    output_div = document.querySelector("#output-list")
    output_div.innerHTML = ""
    
    for person in classmates_list:
        new_line = document.createElement("p")
        new_line.innerText = person.introduce()
        output_div.appendChild(new_line)

def toggle_list(event):
    output_div = document.querySelector("#output-list")
    show_btn = document.querySelector("#show-btn")
    
    if output_div.style.display == "none":
        display_all()
        output_div.style.display = "block"
        show_btn.innerText = ".✦ ݁˖ ʜɪᴅᴇ ᴄʟᴀꜱꜱᴍᴀᴛᴇ ʟɪꜱᴛ 𓋜"
    else:
        output_div.style.display = "none"
        show_btn.innerText = ".✦ ݁˖ ꜱʜᴏᴡ ᴄʟᴀꜱꜱᴍᴀᴛᴇ ʟɪꜱᴛ 𓋜"

def add_new_classmate(event):
    name = document.querySelector("#nameInput").value
    section = document.querySelector("#sectionSelect").value
    subject = document.querySelector("#subjectSelect").value

    if name and section and subject:

        new_student = Classmate(name, section, subject)
        classmates_list.append(new_student)
        
        document.querySelector("#output-list").style.display = "block"
        document.querySelector("#show-btn").innerText = ".✦ ݁˖ ʜɪᴅᴇ ᴄʟᴀꜱꜱᴍᴀᴛᴇ ʟɪꜱᴛ 𓋜"
        display_all()
        
        document.querySelector("#nameInput").value = ""
