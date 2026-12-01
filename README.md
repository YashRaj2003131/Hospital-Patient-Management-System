 
# 🏥 Hospital Patient Management System

A Python and Streamlit-based Hospital Patient Management System developed to demonstrate the practical implementation of Data Structures and Algorithms (DSA).

The application helps manage patient records, registrations, emergency cases, and waiting queues through a simple and user-friendly interface.

## ✨ Features

- **Patient Registration:** Register patients with details such as name, age, gender, phone number, disease, and priority.
- **Input Validation:** Validate patient information before registration.
- **Patient Records:** View and manage registered patient details.
- **Patient Search:** Search for patients using Linear Search and Binary Search.
- **Sorting Algorithms:** Sort patient records based on different criteria.
- **Emergency Management:** Give priority to emergency patients.
- **Queue Management:** Manage the patient waiting list using FIFO.
- **Undo Operation:** Undo the most recent patient registration using a Stack.
- **Dashboard:** View patient statistics and hospital activity.

## 🧠 DSA Concepts Implemented

| DSA Concept | Application |
|---|---|
| Insertion Sort | Sort patients by Patient ID |
| Bubble Sort | Sort patients by Age |
| Selection Sort | Sort patients by Waiting Time |
| Merge Sort | Sort patients alphabetically |
| Quick Sort | Sort patients by Emergency Priority |
| Linear Search | Search patients by name or ID |
| Binary Search | Search patients by Patient ID |
| Stack | Undo the last patient registration |
| Queue | Manage the patient waiting list |
| Priority Queue | Handle emergency patients first |

## 🛠️ Technologies Used

- Python 3.13.5
- Streamlit 1.67.0
- Visual Studio Code
- Git and GitHub

## 📁 Project Structure

```text
Hospital-Patient-Management-System/
│
├── app.py
│
├── modules/
│   ├── patient_records.py
│   ├── insertion_sort.py
│   ├── bubble_sort.py
│   ├── selection_sort.py
│   ├── merge_sort.py
│   ├── quick_sort.py
│   ├── undo_stack.py
│   ├── queue_management.py
│   ├── priority_queue.py
│   ├── linear_search.py
│   └── binary_search.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Hospital-Patient-Management-System.git
```

### 2. Open the Project Folder

```bash
cd Hospital-Patient-Management-System
```

### 3. Create a Virtual Environment

```bash
python3 -m venv venv
```

### 4. Activate the Virtual Environment

**macOS / Linux:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your web browser.

## 👥 Team Members

This project was developed collaboratively by a team of five members as part of an academic Data Structures and Algorithms project.

- Team Member 1
- Team Member 2
- Team Member 3
- Team Member 4
- Team Member 5

## 🎯 Project Objective

The main objective of this project is to understand and demonstrate how different Data Structures and Algorithms can be applied to solve practical problems in hospital management.

---

**Note:** This is an academic project. Patient information is currently managed using in-memory Python data structures and is not intended for real hospital use.
