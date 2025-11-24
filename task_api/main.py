from fastapi import FastAPI
from pydantic import BaseModel
from db import connect_db

app = FastAPI()

class Task(BaseModel):
    title: str
    description: str
    status: str
    due_date: str

@app.post("/tasks")
def create_task(task: Task):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tasks (title, description, status, due_date) VALUES (?, ?, ?, ?)",
        (task.title, task.description, task.status, task.due_date)
    )
    conn.commit()
    conn.close()
    return {"message": "Task created"}

@app.get("/tasks")
def get_tasks():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()
    columns = [col[0] for col in cursor.description]
    conn.close()
    return [dict(zip(columns, row)) for row in rows]

@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE tasks SET title=?, description=?, status=?, due_date=? WHERE task_id=?",
        (task.title, task.description, task.status, task.due_date, task_id)
    )
    conn.commit()
    conn.close()
    return {"message": "Task updated"}

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE task_id=?", (task_id,))
    conn.commit()
    conn.close()
    return {"message": "Task deleted"}

@app.post("/assign/{task_id}/{user_name}")
def assign_task(task_id: int, user_name: str):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO task_assignee (task_id, user_name) VALUES (?, ?)",
        (task_id, user_name)
    )
    conn.commit()
    conn.close()
    return {"message": "User assigned to task"}

# Run server
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
