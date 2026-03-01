from fastapi import FastAPI
from fastapi.responses import FileResponse
from models import User14, User15, Feedback

app = FastAPI()

feedbacks = []

current_user = User14(name="Иван Иванов", id=1)

@app.get("/hello")
def read_root():
    return {"message": "Авторелоад действительно работает"}

@app.get("/")
def read_html():
    return FileResponse("index.html")

@app.post("/calculate")
def calculate(num1: int, num2: int):
    return {"result": num1 + num2}

@app.get("/users")
def get_users():
    return current_user

@app.post("/user")
def check_user_age(user: User15):
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }

@app.post("/feedback")
def submit_feedback(feedback: Feedback):
    feedbacks.append(feedback.model_dump())
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}