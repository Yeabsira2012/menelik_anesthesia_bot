import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
import json
import os
import re

# ============================================================
# BOT TOKEN
# ============================================================
BOT_TOKEN = "8704296544:AAFoQSLTF34nzUJkiDvzD2Sp315EKEQKeNY"

bot = telebot.TeleBot(BOT_TOKEN)

DATA_FILE = "anesthesia_data.json"

# ============================================================
# SECRET ADMIN CODE
# ============================================================
SECRET_ADMIN_CODE = "MENELIK2024"

# Session storage
user_sessions = {}
admin_sessions = {}
temp_data = {}
awaiting_password = {}
awaiting_new_password = {}
admin_mark_entry = {}

# ============================================================
# 23 STUDENTS
# ============================================================
STUDENTS = {
    "Ans/R/001/17": {"name": "Abel Denu Demisse", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/002/17": {"name": "Akselisa Afewerk Bekele", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/003/17": {"name": "Arsema Gebru Hiluf", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/005/17": {"name": "Bezawit Damtew Mekonnen", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/007/17": {"name": "Christilobe Kibru Kidane", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/008/17": {"name": "Diborah Abiy Kebebe", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/010/17": {"name": "Kidist Brhanemese Tekele", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/012/17": {"name": "Mahder Birhanu Bekele", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/014/17": {"name": "Mahlet Tesfay Hailesgni", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/015/17": {"name": "Mebruk Issa Qumbi", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/016/17": {"name": "Mena Astawesegn Teshome", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/018/17": {"name": "Mihret Feyisa Legesse", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/019/17": {"name": "Natnael Teferi Afework", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/020/17": {"name": "Nuhamin Gimma Ashene", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/021/17": {"name": "Rakeb Mesfin Welkedidan", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/023/17": {"name": "Rediet Bishu Asfaw", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/024/17": {"name": "Rediet Tilahun Tesfaye", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/025/17": {"name": "Robel Zewdu Dinka", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/027/17": {"name": "Tigist Worku Reta", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/029/17": {"name": "Tsion Nigussie Ibsa", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/030/17": {"name": "Yeasbira Getachew Melse", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/031/17": {"name": "Yeadona Zerihun Qumbu", "password": "ans@123", "must_change": True, "marks": {}},
    "Ans/R/032/17": {"name": "Yeite Haimanot Ashenafi", "password": "ans@123", "must_change": True, "marks": {}}
}

# ============================================================
# COURSES (17 courses)
# ============================================================
COURSES = {
    "AnstM-2173": {"name": "Introduction to Anesthesia II", "ects": 4,
        "components": [("Written Exam", 30), ("Oral Exam", 10), ("OSCE", 20), ("DOPS", 10), ("CBD", 10), ("PCE", 10), ("Continuous", 10)]},
    "SINE 1012": {"name": "Inclusiveness", "ects": 5,
        "components": [("Written Exam", 60), ("Assignment", 20), ("Continuous", 20)]},
    "BioMM-2192": {"name": "Basics of Biomedical Sciences", "ects": 2,
        "components": [("Written End", 40), ("Written Progressive", 30), ("PBL", 20), ("OSPE/OSCE", 10)]},
    "BioMM-2202": {"name": "Infection, Immunity & Neoplasia", "ects": 2,
        "components": [("Written End", 40), ("Written Progressive", 30), ("PBL", 20), ("OSPE/OSCE", 10)]},
    "BioMM-2212": {"name": "Cardiovascular System", "ects": 4,
        "components": [("Written End", 40), ("Written Progressive", 30), ("PBL", 20), ("OSPE/OSCE", 10)]},
    "BioMM-2222": {"name": "Respiratory System", "ects": 4,
        "components": [("Written End", 40), ("Written Progressive", 30), ("PBL", 20), ("OSPE/OSCE", 10)]},
    "BioMM-2232": {"name": "Genitourinary", "ects": 3,
        "components": [("Written End", 40), ("Written Progressive", 30), ("PBL", 20), ("OSPE/OSCE", 10)]},
    "BioMM-2242": {"name": "Gastrointestinal System", "ects": 3,
        "components": [("Written End", 40), ("Written Progressive", 30), ("PBL", 20), ("OSPE/OSCE", 10)]},
    "BioMM-2252": {"name": "Musculoskeletal System", "ects": 3,
        "components": [("Written End", 40), ("Written Progressive", 30), ("PBL", 20), ("OSPE/OSCE", 10)]},
    "BioMM-2262": {"name": "Nervous System", "ects": 3,
        "components": [("Written End", 40), ("Written Progressive", 30), ("PBL", 20), ("OSPE/OSCE", 10)]},
    "BioMM-2272": {"name": "Endocrine System", "ects": 3,
        "components": [("Written End", 40), ("Written Progressive", 30), ("PBL", 20), ("OSPE/OSCE", 10)]},
    "MedM-2282": {"name": "Physical Diagnosis", "ects": 3,
        "components": [("Practical Exam", 40), ("Written Exam", 30), ("Progressive", 30)]},
    "DiMoM-2292": {"name": "Diagnostic Modalities", "ects": 4,
        "components": [("Practical Exam", 40), ("Written Exam", 30), ("Progressive", 30)]},
    "IMedM-2302": {"name": "Internal Medicine", "ects": 11,
        "components": [("Practical Exam", 40), ("Written Exam", 30), ("Progressive", 30)]},
    "SurgM-2312": {"name": "Surgery and Orthopedics", "ects": 11,
        "components": [("Practical Exam", 40), ("Written Exam", 30), ("Progressive", 30)]},
    "SPHM-2322": {"name": "Measurement of Health", "ects": 5,
        "components": [("Progressive", 50), ("Mini Project", 15), ("Portfolio", 15), ("Global Rating", 15), ("Final Exam", 5)]},
    "AnstM-2333": {"name": "Basics of Anesthesia", "ects": 5,
        "components": [("Written Exam", 30), ("Oral Exam", 10), ("OSCE", 20), ("DOPS", 10), ("CBD", 10), ("PCE", 10), ("Continuous", 10)]}
}

# ============================================================
# HELPER FUNCTIONS
# ============================================================
def get_grade(score):
    if score >= 90: return "A+"
    if score >= 85: return "A"
    if score >= 80: return "A-"
    if score >= 75: return "B+"
    if score >= 70: return "B"
    if score >= 65: return "C+"
    if score >= 60: return "C"
    if score >= 50: return "D"
    return "F"

def get_grade_emoji(score):
    if score >= 75: return "🟢"
    elif score >= 60: return "🟡"
    else: return "🔴"

def get_grade_points(score):
    if score >= 90: return 4.0
    if score >= 85: return 4.0
    if score >= 80: return 3.75
    if score >= 75: return 3.5
    if score >= 70: return 3.0
    if score >= 65: return 2.5
    if score >= 60: return 2.0
    if score >= 50: return 1.0
    return 0.0

def calculate_total(marks, course_code):
    if not marks or course_code not in marks:
        return None
    total = 0
    for comp_name, max_val in COURSES[course_code]["components"]:
        if comp_name not in marks[course_code]:
            return None
        total += marks[course_code][comp_name]
    return total

def calculate_gpa(student_id):
    total_points = 0
    total_ects = 0
    for code, course in COURSES.items():
        total = calculate_total(STUDENTS[student_id]["marks"], code)
        if total is not None:
            total_points += get_grade_points(total) * course["ects"]
            total_ects += course["ects"]
    return round(total_points / total_ects, 2) if total_ects > 0 else 0

def load_data():
    global SECRET_ADMIN_CODE
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
                for sid in data.get("students", {}):
                    if sid in STUDENTS:
                        STUDENTS[sid]["password"] = data["students"][sid].get("password", "ans@123")
                        STUDENTS[sid]["must_change"] = data["students"][sid].get("must_change", True)
                        STUDENTS[sid]["marks"] = data["students"][sid].get("marks", {})
                if "admin_code" in data:
                    SECRET_ADMIN_CODE = data["admin_code"]
        except:
            pass

def save_data():
    data = {"students": {}, "admin_code": SECRET_ADMIN_CODE}
    for sid, student in STUDENTS.items():
        data["students"][sid] = {
            "password": student["password"],
            "must_change": student["must_change"],
            "marks": student["marks"]
        }
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

# Initialize empty marks for all students
for sid in STUDENTS:
    if "marks" not in STUDENTS[sid]:
        STUDENTS[sid]["marks"] = {}

# Sample data for first student
if not STUDENTS["Ans/R/001/17"]["marks"]:
    STUDENTS["Ans/R/001/17"]["marks"] = {
        "AnstM-2173": {"Written Exam": 25, "Oral Exam": 8, "OSCE": 16, "DOPS": 8, "CBD": 7, "PCE": 8, "Continuous": 8},
        "AnstM-2333": {"Written Exam": 28, "Oral Exam": 9, "OSCE": 18, "DOPS": 9, "CBD": 9, "PCE": 9, "Continuous": 9},
    }

load_data()
save_data()

# ============================================================
# MAIN MENUS
# ============================================================
def get_main_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(KeyboardButton("📊 My Results"), KeyboardButton("🔑 Change Password"))
    markup.add(KeyboardButton("❓ Help"), KeyboardButton("🚪 Logout"))
    return markup

def get_start_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=1)
    markup.add(KeyboardButton("👑 Admin Login"))
    return markup

def get_course_list_buttons(student_id):
    markup = InlineKeyboardMarkup(row_width=1)
    for code, course in COURSES.items():
        total = calculate_total(STUDENTS[student_id]["marks"], code)
        if total is not None:
            emoji = get_grade_emoji(total)
            status = f"{emoji} {get_grade(total)}"
        else:
            status = "⏳ Pending"
        markup.add(InlineKeyboardButton(f"📚 {course['name']} - {status}", callback_data=f"view_course_{code}"))
    markup.add(InlineKeyboardButton("🏠 Back to Menu", callback_data="back_to_menu"))
    return markup

def get_admin_panel_buttons():
    markup = InlineKeyboardMarkup(row_width=2)
    markup.add(InlineKeyboardButton("📊 All Students GPA", callback_data="admin_allstudents"))
    markup.add(InlineKeyboardButton("🔐 Reset Student Password", callback_data="admin_resetpw"))
    markup.add(InlineKeyboardButton("📝 Add/Edit Marks (Step by Step)", callback_data="admin_addmarks_start"))
    markup.add(InlineKeyboardButton("🔑 Change Admin Code", callback_data="admin_changepw"))
    markup.add(InlineKeyboardButton("❌ Close", callback_data="admin_close"))
    return markup

def get_student_list_buttons():
    markup = InlineKeyboardMarkup(row_width=1)
    for sid, student in STUDENTS.items():
        name_display = student['name'][:30]
        markup.add(InlineKeyboardButton(f"{name_display} ({sid})", callback_data=f"select_student_{sid}"))
    return markup

# ============================================================
# START COMMAND
# ============================================================
@bot.message_handler(commands=['start'])
def start(message):
    markup = get_start_menu()
    bot.reply_to(message, """
🎓 *MENELIK II ANESTHESIA DEPARTMENT*
📚 *Year II Results Bot*

*To view your results:* Just send your Student ID!
Example: `Ans/R/001/17`

*First time:* Default password is `ans@123`
You will be asked to create a new password.

*Admin:* Tap 👑 Admin Login below
""", parse_mode='Markdown', reply_markup=markup)

# ============================================================
# ADMIN LOGIN
# ============================================================
@bot.message_handler(func=lambda message: message.text == "👑 Admin Login")
def admin_login_button(message):
    bot.reply_to(message, "🔐 *Admin Access*\n\nPlease enter the secret admin code:", parse_mode='Markdown')
    bot.register_next_step_handler(message, check_admin_code)

def check_admin_code(message):
    if message.text == SECRET_ADMIN_CODE:
        admin_sessions[message.chat.id] = True
        bot.reply_to(message, "✅ *Access Granted!*\n\nWelcome to Admin Panel.", parse_mode='Markdown')
        admin_panel(message)
    else:
        bot.reply_to(message, "❌ *Access Denied!*\n\nIncorrect admin code.", parse_mode='Markdown')

def admin_panel(message):
    if message.chat.id not in admin_sessions:
        bot.reply_to(message, "❌ Admin access required.")
        return
    bot.reply_to(message, "👑 *Admin Control Panel*\n\nSelect an option:", parse_mode='Markdown', reply_markup=get_admin_panel_buttons())

# ============================================================
# STUDENT LOGIN
# ============================================================
@bot.message_handler(func=lambda message: True, content_types=['text'])
def handle_all_messages(message):
    chat_id = message.chat.id
    text = message.text.strip()
    
    if chat_id in user_sessions:
        if text == "📊 My Results":
            show_course_list(message)
        elif text == "🔑 Change Password":
            change_password_start(message)
        elif text == "❓ Help":
            help_button(message)
        elif text == "🚪 Logout":
            logout(message)
        else:
            bot.reply_to(message, "Use the menu buttons below 👇", reply_markup=get_main_menu())
        return
    
    if chat_id in awaiting_password:
        check_password(message)
        return
    
    if chat_id in awaiting_new_password:
        process_new_password(message)
        return
    
    if text.startswith("Ans/R/") and "/" in text and len(text) > 10:
        student_id = text
        if student_id in STUDENTS:
            awaiting_password[chat_id] = student_id
            bot.reply_to(message, f"🔐 *Student ID:* `{student_id}`\n\nPlease enter your password:", parse_mode='Markdown')
        else:
            bot.reply_to(message, f"❌ Student ID `{text}` not found.\n\nPlease check your ID.", parse_mode='Markdown')
        return
    
    markup = get_start_menu()
    bot.reply_to(message, """
🎓 *MENELIK II ANESTHESIA DEPARTMENT*

*To view your results:* Just send your Student ID!
Example: `Ans/R/001/17`

*Admin:* Tap 👑 Admin Login
""", parse_mode='Markdown', reply_markup=markup)

def check_password(message):
    chat_id = message.chat.id
    student_id = awaiting_password[chat_id]
    password = message.text.strip()
    
    if STUDENTS[student_id]["password"] == password:
        user_sessions[chat_id] = student_id
        del awaiting_password[chat_id]
        
        if STUDENTS[student_id]["must_change"]:
            awaiting_new_password[chat_id] = student_id
            bot.reply_to(message, f"✅ Welcome {STUDENTS[student_id]['name']}! 👋\n\n⚠️ *First time login!*\n\nPlease create a new password (minimum 4 characters):", parse_mode='Markdown')
        else:
            bot.reply_to(message, f"✅ Welcome back {STUDENTS[student_id]['name']}! 👋\n\nUse the buttons below:", reply_markup=get_main_menu())
    else:
        bot.reply_to(message, "❌ Wrong password. Please try again.\n\nEnter your password:")

def process_new_password(message):
    chat_id = message.chat.id
    student_id = awaiting_new_password[chat_id]
    new_password = message.text.strip()
    
    if len(new_password) < 4:
        bot.reply_to(message, "❌ Password must be at least 4 characters. Please try again:")
        return
    
    STUDENTS[student_id]["password"] = new_password
    STUDENTS[student_id]["must_change"] = False
    save_data()
    
    del awaiting_new_password[chat_id]
    bot.reply_to(message, f"✅ Password changed successfully!\n\nWelcome to the portal! 👋", reply_markup=get_main_menu())

def change_password_start(message):
    chat_id = message.chat.id
    if chat_id not in user_sessions:
        return
    awaiting_new_password[chat_id] = user_sessions[chat_id]
    bot.reply_to(message, "🔐 *Change Password*\n\nEnter your new password (minimum 4 characters):", parse_mode='Markdown')

def logout(message):
    chat_id = message.chat.id
    if chat_id in user_sessions:
        del user_sessions[chat_id]
    bot.reply_to(message, "✅ Logged out successfully!\n\nSend your ID to login again.")

def help_button(message):
    help_text = """
📚 *How to Use the Bot*

1️⃣ *Send your Student ID*
Example: `Ans/R/001/17`

2️⃣ *Enter your password*
Default password: `ans@123`

3️⃣ *First time login?*
Create a new password (4+ characters)

4️⃣ *Use the buttons*
- 📊 My Results → See all courses
- 📚 Tap any course to see detailed marks
- 🔑 Change Password
- 🚪 Logout

*Admin:* Tap 👑 Admin Login from /start
"""
    bot.reply_to(message, help_text, parse_mode='Markdown')

def show_course_list(message):
    chat_id = message.chat.id
    student_id = user_sessions[chat_id]
    
    gpa = calculate_gpa(student_id)
    completed = 0
    for code in COURSES:
        if calculate_total(STUDENTS[student_id]["marks"], code) is not None:
            completed += 1
    
    gpa_card = f"┌─────────────────────────────────────┐\n"
    gpa_card += f"│ 👩‍🎓 {STUDENTS[student_id]['name'][:35]:<35} │\n"
    gpa_card += f"│ 🆔 {student_id:<37} │\n"
    gpa_card += "├─────────────────────────────────────┤\n"
    
    if gpa >= 3.5:
        gpa_display = f"🌟 GPA: {gpa}"
    elif gpa >= 3.0:
        gpa_display = f"✅ GPA: {gpa}"
    elif gpa >= 2.0:
        gpa_display = f"📘 GPA: {gpa}"
    else:
        gpa_display = f"⚠️ GPA: {gpa}"
    
    gpa_card += f"│ {gpa_display:<41} │\n"
    gpa_card += f"│ ✅ Completed: {completed}/{len(COURSES)} courses{' ' * (20 - len(str(completed)))} │\n"
    
    if gpa >= 3.5:
        msg = "🎉 EXCELLENT! Keep it up!"
    elif gpa >= 3.0:
        msg = "✅ GOOD STANDING"
    elif gpa >= 2.0:
        msg = "📘 SATISFACTORY"
    else:
        msg = "⚠️ ACADEMIC PROBATION"
    
    gpa_card += f"│ {msg:<41} │\n"
    gpa_card += "└─────────────────────────────────────┘\n"
    
    bot.reply_to(message, gpa_card, parse_mode='Markdown')
    bot.reply_to(message, "📚 *Select a course to view detailed results:*", 
                parse_mode='Markdown', reply_markup=get_course_list_buttons(student_id))

# ============================================================
# STUDENT COURSE DETAILS
# ============================================================
@bot.callback_query_handler(func=lambda call: call.data.startswith("view_course_"))
def view_course_details(call):
    chat_id = call.message.chat.id
    if chat_id not in user_sessions:
        bot.answer_callback_query(call.id, "Please login first")
        return
    
    course_code = call.data.replace("view_course_", "")
    student_id = user_sessions[chat_id]
    
    course = COURSES[course_code]
    marks = STUDENTS[student_id]["marks"].get(course_code, {})
    total = calculate_total(STUDENTS[student_id]["marks"], course_code)
    
    text = f"📚 *{course['name']}*\n"
    text += f"🆔 `{course_code}` | 📊 ECTS: {course['ects']}\n\n"
    text += "┌─────────────────────────────────────┐\n"
    text += "│          📝 ASSESSMENT BREAKDOWN    │\n"
    text += "├─────────────────────────────────────┤\n"
    
    if total is not None:
        for comp_name, max_val in course["components"]:
            val = marks.get(comp_name, 0)
            bar = "█" * int((val / max_val) * 20) + "░" * (20 - int((val / max_val) * 20))
            text += f"│ {comp_name:<18} │ {val:>2}/{max_val:<2} │ {bar} │\n"
        
        text += "├─────────────────────────────────────┤\n"
        grade = get_grade(total)
        grade_emoji = get_grade_emoji(total)
        points = get_grade_points(total)
        text += f"│ {'TOTAL':<18} │ {total:>2}/100 │ {grade_emoji} {grade:<2} │\n"
        text += f"│ {'Grade Points':<18} │ {points:<10} │         │\n"
        text += "└─────────────────────────────────────┘\n"
    else:
        text += "│          ⏳ NOT YET ENTERED          │\n"
        text += "└─────────────────────────────────────┘\n"
    
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("◀️ Back to Course List", callback_data="back_to_courses"))
    
    bot.edit_message_text(text, chat_id, call.message.message_id, parse_mode='Markdown', reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "back_to_courses")
def back_to_courses(call):
    chat_id = call.message.chat.id
    if chat_id not in user_sessions:
        bot.answer_callback_query(call.id, "Please login first")
        return
    
    student_id = user_sessions[chat_id]
    
    gpa = calculate_gpa(student_id)
    completed = 0
    for code in COURSES:
        if calculate_total(STUDENTS[student_id]["marks"], code) is not None:
            completed += 1
    
    gpa_card = f"┌─────────────────────────────────────┐\n"
    gpa_card += f"│ 👩‍🎓 {STUDENTS[student_id]['name'][:35]:<35} │\n"
    gpa_card += f"│ 🆔 {student_id:<37} │\n"
    gpa_card += "├─────────────────────────────────────┤\n"
    
    if gpa >= 3.5:
        gpa_display = f"🌟 GPA: {gpa}"
    elif gpa >= 3.0:
        gpa_display = f"✅ GPA: {gpa}"
    elif gpa >= 2.0:
        gpa_display = f"📘 GPA: {gpa}"
    else:
        gpa_display = f"⚠️ GPA: {gpa}"
    
    gpa_card += f"│ {gpa_display:<41} │\n"
    gpa_card += f"│ ✅ Completed: {completed}/{len(COURSES)} courses{' ' * (20 - len(str(completed)))} │\n"
    gpa_card += "└─────────────────────────────────────┘\n"
    
    bot.edit_message_text(gpa_card, chat_id, call.message.message_id, parse_mode='Markdown')
    bot.send_message(chat_id, "📚 *Select a course to view detailed results:*", 
                    parse_mode='Markdown', reply_markup=get_course_list_buttons(student_id))

@bot.callback_query_handler(func=lambda call: call.data == "back_to_menu")
def back_to_menu(call):
    chat_id = call.message.chat.id
    bot.edit_message_text("✅ Returned to main menu. Use the buttons below.", 
                         chat_id, call.message.message_id)
    bot.send_message(chat_id, "Main Menu:", reply_markup=get_main_menu())

# ============================================================
# ADMIN ADD MARKS (Step by Step)
# ============================================================
@bot.callback_query_handler(func=lambda call: call.data == "admin_addmarks_start")
def add_marks_start(call):
    if call.message.chat.id not in admin_sessions:
        bot.answer_callback_query(call.id, "Access denied")
        return
    
    bot.edit_message_text("📝 *Step 1: Select Student*\n\nChoose a student from the list below:", 
                         call.message.chat.id, call.message.message_id, 
                         parse_mode='Markdown', reply_markup=get_student_list_buttons())

@bot.callback_query_handler(func=lambda call: call.data.startswith("select_student_"))
def select_course_for_marks(call):
    sid = call.data.replace("select_student_", "")
    admin_mark_entry[call.message.chat.id] = {
        "student_id": sid,
        "marks": {},
        "current_component_index": 0,
        "course_code": None
    }
    
    markup = InlineKeyboardMarkup(row_width=1)
    for code, course in COURSES.items():
        markup.add(InlineKeyboardButton(f"📚 {course['name']}", callback_data=f"mark_course_{code}"))
    markup.add(InlineKeyboardButton("❌ Cancel", callback_data="admin_close"))
    
    bot.edit_message_text(f"📝 *Step 2: Select Course*\n\n👩‍🎓 Student: {STUDENTS[sid]['name']}", 
                         call.message.chat.id, call.message.message_id, 
                         parse_mode='Markdown', reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("mark_course_"))
def start_component_entry(call):
    course_code = call.data.replace("mark_course_", "")
    chat_id = call.message.chat.id
    
    admin_mark_entry[chat_id]["course_code"] = course_code
    admin_mark_entry[chat_id]["current_component_index"] = 0
    admin_mark_entry[chat_id]["marks"] = {}
    
    student_id = admin_mark_entry[chat_id]["student_id"]
    existing = STUDENTS[student_id]["marks"].get(course_code, {})
    admin_mark_entry[chat_id]["marks"] = existing.copy()
    
    show_next_component(call.message.chat.id, call.message.message_id)

def show_next_component(chat_id, message_id):
    entry = admin_mark_entry.get(chat_id)
    if not entry:
        return
    
    course_code = entry["course_code"]
    course = COURSES[course_code]
    components = course["components"]
    current_idx = entry["current_component_index"]
    
    if current_idx >= len(components):
        show_summary(chat_id, message_id)
        return
    
    comp_name, max_val = components[current_idx]
    current_value = entry["marks"].get(comp_name, "")
    
    markup = InlineKeyboardMarkup(row_width=3)
    markup.add(
        InlineKeyboardButton("✅ NEXT", callback_data="next_component"),
        InlineKeyboardButton("⏭️ SKIP", callback_data="skip_component"),
        InlineKeyboardButton("❌ CANCEL", callback_data="admin_close")
    )
    
    text = f"📝 *Enter Marks - Step {current_idx + 1}/{len(components)}*\n\n"
    text += f"📚 *Course:* {course['name']}\n"
    text += f"📋 *Component:* {comp_name}\n"
    text += f"📊 *Max Marks:* {max_val}\n\n"
    if current_value:
        text += f"📌 *Current value:* {current_value}\n\n"
    text += f"✏️ *Type the score (0-{max_val}):*"
    
    bot.edit_message_text(text, chat_id, message_id, parse_mode='Markdown', reply_markup=markup)
    bot.register_next_step_handler_by_chat_id(chat_id, process_component_value)

def process_component_value(message):
    chat_id = message.chat.id
    if chat_id not in admin_mark_entry:
        bot.reply_to(message, "Session expired. Start over from Admin Panel.")
        return
    
    entry = admin_mark_entry[chat_id]
    course_code = entry["course_code"]
    course = COURSES[course_code]
    components = course["components"]
    current_idx = entry["current_component_index"]
    comp_name, max_val = components[current_idx]
    
    try:
        value = int(message.text.strip())
        if 0 <= value <= max_val:
            entry["marks"][comp_name] = value
            entry["current_component_index"] += 1
            show_next_component(chat_id, message.message_id)
        else:
            bot.reply_to(message, f"❌ Value must be between 0 and {max_val}. Try again:")
            bot.register_next_step_handler(message, process_component_value)
    except ValueError:
        bot.reply_to(message, "❌ Please enter a valid number. Try again:")
        bot.register_next_step_handler(message, process_component_value)

@bot.callback_query_handler(func=lambda call: call.data == "next_component")
def next_component_callback(call):
    bot.answer_callback_query(call.id, "Type the score in the chat")

@bot.callback_query_handler(func=lambda call: call.data == "skip_component")
def skip_component(call):
    chat_id = call.message.chat.id
    if chat_id not in admin_mark_entry:
        bot.answer_callback_query(call.id, "Session expired")
        return
    
    entry = admin_mark_entry[chat_id]
    entry["current_component_index"] += 1
    show_next_component(chat_id, call.message.message_id)

def show_summary(chat_id, message_id):
    entry = admin_mark_entry[chat_id]
    student_id = entry["student_id"]
    course_code = entry["course_code"]
    course = COURSES[course_code]
    marks = entry["marks"]
    
    total = sum(marks.values()) if marks else 0
    grade = get_grade(total)
    grade_emoji = get_grade_emoji(total)
    
    text = f"📝 *Marks Summary*\n\n"
    text += f"👩‍🎓 *Student:* {STUDENTS[student_id]['name']}\n"
    text += f"📚 *Course:* {course['name']}\n\n"
    text += "┌─────────────────────────────────────┐\n"
    
    for comp_name, max_val in course["components"]:
        val = marks.get(comp_name, "❌")
        text += f"│ {comp_name:<20} │ {val:>3}/{max_val:<3} │\n"
    
    text += "├─────────────────────────────────────┤\n"
    text += f"│ {'TOTAL':<20} │ {total:>3}/100 │\n"
    text += f"│ {'GRADE':<20} │ {grade_emoji} {grade:<7} │\n"
    text += "└─────────────────────────────────────┘\n"
    
    markup = InlineKeyboardMarkup(row_width=2)
    markup.add(
        InlineKeyboardButton("✅ SAVE", callback_data="save_marks"),
        InlineKeyboardButton("📝 ADD ANOTHER", callback_data="admin_addmarks_start"),
        InlineKeyboardButton("❌ CANCEL", callback_data="admin_close")
    )
    
    bot.edit_message_text(text, chat_id, message_id, parse_mode='Markdown', reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "save_marks")
def save_marks(call):
    chat_id = call.message.chat.id
    if chat_id not in admin_mark_entry:
        bot.answer_callback_query(call.id, "Session expired")
        return
    
    entry = admin_mark_entry[chat_id]
    student_id = entry["student_id"]
    course_code = entry["course_code"]
    marks = entry["marks"]
    
    if course_code not in STUDENTS[student_id]["marks"]:
        STUDENTS[student_id]["marks"][course_code] = {}
    STUDENTS[student_id]["marks"][course_code] = marks
    save_data()
    
    total = sum(marks.values())
    grade = get_grade(total)
    
    bot.edit_message_text(f"✅ *Marks Saved Successfully!*\n\n👩‍🎓 {STUDENTS[student_id]['name']}\n📚 {COURSES[course_code]['name']}\n📊 Total: {total}/100\n🎯 Grade: {grade}",
                         chat_id, call.message.message_id, parse_mode='Markdown')
    
    del admin_mark_entry[chat_id]
    
    markup = InlineKeyboardMarkup(row_width=2)
    markup.add(
        InlineKeyboardButton("📝 Add Another", callback_data="admin_addmarks_start"),
        InlineKeyboardButton("📊 View All Students", callback_data="admin_allstudents"),
        InlineKeyboardButton("❌ Close", callback_data="admin_close")
    )
    bot.send_message(chat_id, "What would you like to do next?", reply_markup=markup)

# ============================================================
# OTHER ADMIN CALLBACKS
# ============================================================
@bot.callback_query_handler(func=lambda call: call.data == "admin_allstudents")
def admin_allstudents(call):
    if call.message.chat.id not in admin_sessions:
        bot.answer_callback_query(call.id, "Access denied")
        return
    
    result = "📊 *ALL STUDENTS GPA REPORT*\n\n"
    for sid, student in STUDENTS.items():
        gpa = calculate_gpa(sid)
        if gpa >= 3.5:
            emoji = "🌟"
        elif gpa >= 3.0:
            emoji = "✅"
        elif gpa >= 2.0:
            emoji = "📘"
        else:
            emoji = "⚠️"
        result += f"{emoji} *{student['name']}*\n   🆔 `{sid}`\n   📊 GPA: {gpa}\n\n"
    bot.edit_message_text(result, call.message.chat.id, call.message.message_id, parse_mode='Markdown', reply_markup=get_admin_panel_buttons())

@bot.callback_query_handler(func=lambda call: call.data == "admin_resetpw")
def admin_resetpw_start(call):
    if call.message.chat.id not in admin_sessions:
        bot.answer_callback_query(call.id, "Access denied")
        return
    
    bot.edit_message_text("🔐 *Reset Password*\n\nSend: `reset StudentID newpassword`\n\nExample: `reset Ans/R/001/17 newpass123`", 
                         call.message.chat.id, call.message.message_id, parse_mode='Markdown')
    bot.register_next_step_handler(call.message, process_reset_password)

@bot.callback_query_handler(func=lambda call: call.data == "admin_changepw")
def change_admin_code_start(call):
    if call.message.chat.id not in admin_sessions:
        bot.answer_callback_query(call.id, "Access denied")
        return
    bot.edit_message_text("🔑 *Change Admin Code*\n\nEnter new code (min 6 characters):", 
                         call.message.chat.id, call.message.message_id, parse_mode='Markdown')
    bot.register_next_step_handler(call.message, save_admin_code)

@bot.callback_query_handler(func=lambda call: call.data == "admin_close")
def admin_close(call):
    bot.edit_message_text("Admin panel closed. Use /start to return.", 
                         call.message.chat.id, call.message.message_id)

def process_reset_password(message):
    parts = message.text.split()
    if len(parts) != 3 or parts[0].lower() != "reset":
        bot.reply_to(message, "❌ Use: reset ID newpassword")
        return
    sid, newpw = parts[1], parts[2]
    if sid not in STUDENTS:
        bot.reply_to(message, f"❌ Student {sid} not found")
        return
    if len(newpw) < 4:
        bot.reply_to(message, "❌ Password must be 4+ characters")
        return
    STUDENTS[sid]["password"] = newpw
    STUDENTS[sid]["must_change"] = True
    save_data()
    bot.reply_to(message, f"✅ Password reset for {STUDENTS[sid]['name']}\nNew password: `{newpw}`", parse_mode='Markdown')

def save_admin_code(message):
    global SECRET_ADMIN_CODE
    new_code = message.text.strip()
    if len(new_code) < 6:
        bot.reply_to(message, "❌ Code must be 6+ characters")
        return
    SECRET_ADMIN_CODE = new_code
    save_data()
    bot.reply_to(message, f"✅ Admin code changed to: `{new_code}`", parse_mode='Markdown')

print("=" * 60)
print("🤖 Menelik II Anesthesia Bot is RUNNING!")
print(f"🔐 Admin code: {SECRET_ADMIN_CODE}")
print(f"📊 Students: {len(STUDENTS)}")
print(f"📚 Courses: {len(COURSES)}")
print("✨ BOT RUNNING 24/7 ON KOYEB!")
print("=" * 60)
bot.infinity_polling()
