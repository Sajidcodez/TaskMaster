```
████████╗ █████╗ ███████╗██╗  ██╗███╗   ███╗ █████╗ ███████╗████████╗███████╗██████╗ 
╚══██╔══╝██╔══██╗██╔════╝██║ ██╔╝████╗ ████║██╔══██╗██╔════╝╚══██╔══╝██╔════╝██╔══██╗
   ██║   ███████║███████╗█████╔╝ ██╔████╔██║███████║███████╗   ██║   █████╗  ██████╔╝
   ██║   ██╔══██║╚════██║██╔═██╗ ██║╚██╔╝██║██╔══██║╚════██║   ██║   ██╔══╝  ██╔══██╗
   ██║   ██║  ██║███████║██║  ██╗██║ ╚═╝ ██║██║  ██║███████║   ██║   ███████╗██║  ██║
   ╚═╝   ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝  ╚═╝╚══════╝   ╚═╝   ╚══════╝╚═╝  ╚═╝
```

A simple to-do list application with both CLI and web interface via flask

> **✨ Disclaimer: I was told by a principal Software engineer that you truly haven't made it as a SWE until you have made a to-do app and that every great SWE has made one to-do list in their career, it's a rite of passage to the next level, without one you are an imposter and I don't want to be an impostor so here's mine 🎮 ✨**

## What it does

TaskMaster lets you manage your tasks with features like:
- Add, edit, delete, and mark tasks as complete
- Set priorities (low, medium, high)
- Add due dates and notes
- View overdue and upcoming tasks
- Clear all completed tasks

## How to run

### CLI Version
```bash
python main.py
```
Follow the on-screen menu to manage your tasks. Tasks are saved in `todos.json`.

### Web Version
```bash
python web_app.py
```
Then open your browser to `http://localhost:5000` to access the web interface.

## Requirements
- Python 3.7+
- Flask (for web version)
