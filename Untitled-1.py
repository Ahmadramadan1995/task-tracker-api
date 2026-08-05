New-Item -ItemType Directory -Path "task-tracker-api\app" -Force
Set-Location task-tracker-api
New-Item -ItemType File -Path "app\__init__.py" -Force
New-Item -ItemType File -Path "app\main.py" -Force
New-Item -ItemType File -Path "requirements.txt" -Force
New-Item -ItemType File -Path ".env.example" -Force
New-Item -ItemType File -Path ".gitignore" -Force
New-Item -ItemType File -Path "README.md" -Force
New-Item -ItemType File -Path "tasks.json" -Force