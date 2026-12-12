# 📚 StudyFlow – Student Productivity Dashboard

A student productivity and task management application built with Python and Streamlit. StudyFlow helps students organize academic tasks, track progress, manage deadlines, and stay productive through an interactive dashboard.

## 🚀 Features

### 📊 Interactive Dashboard
- View total, completed, pending, and overdue tasks.
- Track overall task completion progress.
- Visualize task status and priority using charts.
- View tasks due today and upcoming deadlines.
- Monitor recently created tasks.

### 📝 Task Management
- Add new academic tasks.
- Search tasks by title or subject.
- Filter tasks by subject, priority, and status.
- Edit existing tasks.
- Update task status.
- Delete tasks.

### 💾 Data Storage
- SQLite database integration.
- Automatically stores task information locally.
- Persistent task records between application sessions.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- SQLite

## 📁 Project Structure

```text
STUDENT-PRODUCTIVITY-DASHBOARD/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── database/
    └── student_tasks.db  (generated locally)
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/jani2496/STUDENT-PRODUCTIVITY-DASHBOARD.git
```

### 2. Navigate to the project folder

```bash
cd STUDENT-PRODUCTIVITY-DASHBOARD
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows:**

```powershell
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 🎯 Project Objective

The objective of StudyFlow is to provide students with a simple and interactive platform to organize academic responsibilities, manage deadlines, and monitor productivity.

## 🔮 Future Improvements

- Calendar-based task management.
- Email and deadline reminders.
- User authentication.
- Cloud database integration.
- Weekly and monthly productivity reports.

## 👩‍💻 Author

**Sanika Jani**

- GitHub: [@jani2496](https://github.com/jani2496)

---

⭐ If you find this project useful, consider giving it a star!