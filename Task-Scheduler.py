import os
from datetime import datetime,timedelta
from apscheduler.schedulers.blocking import BlockingScheduler

task_dir="tasks"

os.makedirs(task_dir,exist_ok=True)

task_counter=0

def create_task_file():
    
    global task_counter

    task_counter +=1

    filename=f"task{task_counter}.txt"

    filepath=os.path.join(task_dir,filename)

    with open(filepath,"w") as file:
        file.write(
            f"Task {task_counter} executed successfully!"
        )

    print(f"{filename} created successfully")
    print("Execution time:",datetime.now())

scheduler=BlockingScheduler(
    timezone="Asia/Kolkata"   
)

scheduler.add_job(
    create_task_file,
    trigger="interval",
    seconds=10,
    id="file creation task",
)

print("Scheduler started...")
print("A new task file will be created every 10 seconds.")
print("Press Ctrl+C to stop the scheduler.")

try:
    scheduler.start()
except (KeyboardInterrupt,SystemExit):
    print("Scheduler stopped.")