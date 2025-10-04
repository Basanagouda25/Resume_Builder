# 🧠 Resume Builder (Django + MySQL)

A dynamic web-based **Resume Builder** built with Django that allows users to create, view, and download personalized resumes as PDFs.  
Includes **authentication**, **MySQL integration**, and **clean PDF generation** with conditional sections (shows only what the user adds).

---

## 🚀 Features

- 🔐 **User Authentication** — Secure login, registration, and logout.
- 🧱 **Resume Builder Form** — Add personal details, skills, projects, experience, and education.
- 🗂️ **Dynamic PDF Download** — Generates a professional A4 resume PDF with clean layout.
- 🧮 **MySQL Database** — Stores user data, skills, and projects.
- ✨ **Smart Layout** — Automatically hides empty sections for neat, space-efficient PDFs.

---

## 🛠️ Tech Stack

- **Backend:** Django (Python)
- **Database:** MySQL
- **Frontend:** HTML, CSS (Django Templates)
- **PDF Generation:** xhtml2pdf (Pisa)
- **Authentication:** Django Auth System

---

## 📁 Project Structure

resumebuilder/

│

├── builder/ # Main Django app

│ ├── templates/ # HTML templates

│ ├── views.py # Business logic

│ ├── models.py # Database models

│ ├── urls.py # App routes

│ └── ...

│

├── resumebuilder/ # Project settings folder

│ ├── settings.py

│ ├── urls.py

│ └── ...

│

├── static/ # Static files (CSS, JS, Images)

├── manage.py

└── README.md


---

## ⚙️ Setup Instructions

1. **Clone the repo**
   ```bash
     git clone https://github.com/<your-username>/resume-builder-django.git
     cd resume-builder-django
   ```
2.**Create and activate virtual environment**
  ```
    python -m venv venv
    venv\Scripts\activate   # (on Windows)
  ```

3.**Run migrations**
  ```
    python manage.py migrate
  ```
4.**Start the server**
```
  python manage.py runserver
```
5.**Open in browser**
  ```
    http://127.0.0.1:8000/
  ```
---

## 💡 Future Enhancements

- Add profile image upload  
- Add multiple resume templates  
- Integrate AI suggestions for resume content  

## 🤝 Contributing

Pull requests are welcome!  
For major changes, please open an issue first to discuss what you’d like to modify.

---

## 🧑‍💻 Author

**Basanagouda D**  
📧 [basanagoudad25@gmail.com]  
🌐 [https://www.linkedin.com/in/basanagouda-d-b36523339/]  
