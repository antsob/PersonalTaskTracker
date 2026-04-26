from fastapi import FastAPI, Depends, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
import models, database

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()
templates = Jinja2Templates(directory="templates")

#подключение к БД
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/", response_class=HTMLResponse)
def home(request: Request, db: Session = Depends(get_db)):
    tasks = db.query(models.Task).all()
    return templates.TemplateResponse(request=request, name='index.html', context={'tasks': tasks})

@app.post("/add")
def add_task(title: str = Form(...), description: str = Form(...), db: Session = Depends(get_db)):
    new_task = models.Task(title=title)
    db.add(new_task)
    db.commit()
    return RedirectResponse("/", status_code=303)

@app.get("/delete/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    db.delete(task)
    db.commit()
    return RedirectResponse("/", status_code=303)

