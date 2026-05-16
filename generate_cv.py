import os
import urllib.request
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

def create_cv():
    pdf_path = "Iftikhar_Ali_CV.pdf"
    c = canvas.Canvas(pdf_path, pagesize=letter)
    width, height = letter

    # Avatar setup
    avatar_path = "profile.png"
    temp_avatar = False
    
    if not os.path.exists(avatar_path):
        print(f"{avatar_path} not found. Falling back to default avatar.")
        avatar_url = "https://ui-avatars.com/api/?name=Iftikhar+Ali&size=200&background=2563eb&color=fff&font-size=0.33"
        avatar_path = "avatar_temp.png"
        temp_avatar = True
        try:
            req = urllib.request.Request(avatar_url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req) as response, open(avatar_path, 'wb') as out_file:
                out_file.write(response.read())
        except Exception as e:
            print(f"Could not download avatar: {e}")

    # Header Background
    c.setFillColor(HexColor("#1e293b"))
    c.rect(0, height - 160, width, 160, fill=True, stroke=False)

    # Draw Avatar
    try:
        c.drawImage(avatar_path, 40, height - 140, width=100, height=100, mask='auto')
    except Exception as e:
        print(f"Could not draw avatar: {e}")

    # Name and Title
    c.setFillColor(HexColor("#ffffff"))
    c.setFont("Helvetica-Bold", 24)
    c.drawString(160, height - 70, "Iftikhar Ali")

    c.setFont("Helvetica", 14)
    c.setFillColor(HexColor("#60a5fa"))
    c.drawString(160, height - 95, "AI Engineer & Full Stack Developer")

    # Contact Info
    c.setFont("Helvetica", 10)
    c.setFillColor(HexColor("#ffffff"))
    c.drawString(160, height - 120, "rikbcs204@gmail.com  |  +92 323 5641385  |  Okara, Punjab, Pakistan")

    # Body Content
    text_color = HexColor("#333333")
    heading_color = HexColor("#2563eb")

    def draw_heading(y, title):
        c.setFillColor(heading_color)
        c.setFont("Helvetica-Bold", 14)
        c.drawString(40, y, title)
        c.line(40, y - 5, width - 40, y - 5)

    def draw_body_text(y, text, font="Helvetica", size=11):
        c.setFillColor(text_color)
        c.setFont(font, size)
        c.drawString(40, y, text)

    def draw_bullet(y, text):
        c.setFillColor(heading_color)
        c.circle(45, y + 4, 3, fill=True, stroke=False)
        c.setFillColor(text_color)
        c.setFont("Helvetica", 11)
        c.drawString(60, y, text)

    current_y = height - 200

    # Summary
    draw_heading(current_y, "ABOUT ME")
    current_y -= 25
    draw_body_text(current_y, "Motivated Computer Science student with a strong academic background (3.93 CGPA).")
    current_y -= 20
    draw_body_text(current_y, "Skilled in Flutter, full-stack web dev (Laravel), and AI/ML with Python. Seeking")
    current_y -= 20
    draw_body_text(current_y, "opportunities to apply skills in real-world projects as an AI Engineer & Developer.")
    
    current_y -= 40

    # Skills
    draw_heading(current_y, "CORE SKILLS")
    current_y -= 25
    draw_bullet(current_y, "Mobile & Web Dev: Flutter, Dart, HTML/CSS, JavaScript, PHP (Laravel)")
    current_y -= 20
    draw_bullet(current_y, "AI & Core: Python (AI/ML), C++")
    current_y -= 20
    draw_bullet(current_y, "Cloud & Database: Firebase, Cloudinary")

    current_y -= 40

    # Projects
    draw_heading(current_y, "FEATURED PROJECTS")
    current_y -= 25
    c.setFont("Helvetica-Bold", 12)
    c.setFillColor(text_color)
    c.drawString(40, current_y, "FitTwin App (Flutter + Firebase)")
    current_y -= 15
    draw_body_text(current_y, "Developed a fitness mobile application using Flutter, integrated with Firebase for", size=10)
    current_y -= 15
    draw_body_text(current_y, "authentication and real-time data management.", size=10)

    current_y -= 25
    c.setFont("Helvetica-Bold", 12)
    c.setFillColor(text_color)
    c.drawString(40, current_y, "Inventory Management System (Web App)")
    current_y -= 15
    draw_body_text(current_y, "Built a full-stack web app using HTML/CSS/JS and PHP Laravel with full CRUD capabilities.", size=10)

    current_y -= 40

    # Education
    draw_heading(current_y, "EDUCATION")
    current_y -= 25
    c.setFont("Helvetica-Bold", 12)
    c.setFillColor(text_color)
    c.drawString(40, current_y, "BS Computer Science - COMSATS University Islamabad (Sahiwal)")
    current_y -= 15
    draw_body_text(current_y, "2023 - 2027  |  Current CGPA: 3.93", size=10)

    current_y -= 25
    c.setFont("Helvetica-Bold", 12)
    c.setFillColor(text_color)
    c.drawString(40, current_y, "FSc Pre-Medical - Punjab Group of Colleges, Okara")
    current_y -= 15
    draw_body_text(current_y, "2019 - 2021  |  Marks: 1024 / 1100", size=10)

    current_y -= 25
    c.setFont("Helvetica-Bold", 12)
    c.setFillColor(text_color)
    c.drawString(40, current_y, "Matriculation - Govt CMR High School Okara")
    current_y -= 15
    draw_body_text(current_y, "2017 - 2019  |  Marks: 922 / 1100", size=10)

    c.save()
    
    # cleanup avatar
    if temp_avatar and os.path.exists(avatar_path):
        os.remove(avatar_path)

if __name__ == "__main__":
    create_cv()
    print("PDF created successfully!")
