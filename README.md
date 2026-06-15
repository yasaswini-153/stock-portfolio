# Task Automation Using Python Scripts

## Project Overview
Task Automation Using Python Scripts is a simple Python project that automates file organization. The script scans a selected directory, identifies file types based on extensions, creates folders automatically, and moves files into their respective folders.

## Features
- Automatically organizes files by extension
- Creates folders dynamically
- Reduces manual work
- Improves productivity
- Easy to use and customize

## Technologies Used
- Python 3.x
- OS Module
- Shutil Module

## Project Structure

```
Task-Automation/
│
├── task_automation.py
└── README.md
```

## Requirements
- Python 3.x installed on your system

## Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/task-automation.git
```

2. Navigate to the project folder:

```bash
cd task-automation
```

3. Run the script:

```bash
python task_automation.py
```

## How It Works

1. Enter the target folder path.
2. The script scans all files.
3. It identifies file extensions.
4. Creates folders for each file type.
5. Moves files into the appropriate folders.

## Example

### Before

```
Documents/
├── report.pdf
├── image.jpg
├── notes.txt
├── data.xlsx
```

### After

```
Documents/
├── pdf_files/
│   └── report.pdf
├── jpg_files/
│   └── image.jpg
├── txt_files/
│   └── notes.txt
├── xlsx_files/
│   └── data.xlsx
```

## Learning Outcomes
- Python File Handling
- Automation Techniques
- Working with OS Module
- Working with Shutil Module
- Project Documentation

## Future Enhancements
- GUI using Tkinter
- Scheduled Automation
- Cloud Integration
- Email Notifications
- AI-Based File Categorization

## Author
Kommisetti Yasaswini

## License
This project is for educational and internship purposes.