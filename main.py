from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware

from questions import questions

from database import (
    create_database,
    save_result,
    get_result,
    get_statistics
)


app = FastAPI()


app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)


app.add_middleware(
    SessionMiddleware,
    secret_key="personality_secret_key"
)


templates = Jinja2Templates(
    directory="templates"
)


create_database()



@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )



@app.get("/quiz", response_class=HTMLResponse)
async def start_quiz(request: Request):

    request.session["answers"] = []

    return templates.TemplateResponse(
        request=request,
        name="quiz.html",
        context={
            "question": questions[0],
            "number": 1,
            "total": len(questions)
        }
    )



@app.post("/quiz/{number}/answer", response_class=HTMLResponse)
async def quiz_answer(
    request: Request,
    number: int,
    answer: str = Form(...)
):

    answers = request.session.get(
        "answers",
        []
    )


    answers.append(answer)

    request.session["answers"] = answers


    next_number = number + 1



    # بعد انتهاء الأسئلة

    if next_number > len(questions):


        from report import create_report
        from profile_generator import generate_profile



        scores = {}



        for question, user_answer in zip(
            questions,
            answers
        ):


            option = question["options"].get(
                user_answer,
                {}
            )


            traits = option.get(
                "traits",
                {}
            )



            for trait, value in traits.items():

                scores[trait] = scores.get(
                    trait,
                    0
                ) + value




        report = create_report(scores)


        profile = generate_profile(report)



        result_id = save_result(profile)



        return templates.TemplateResponse(
            request=request,
            name="result.html",
            context={
                "profile": profile,
                "result_id": result_id
            }
        )




    # الانتقال للسؤال التالي

    return templates.TemplateResponse(
        request=request,
        name="quiz.html",
        context={
            "question": questions[next_number - 1],
            "number": next_number,
            "total": len(questions)
        }
    )





@app.get("/result/{result_id}", response_class=HTMLResponse)
async def shared_result(
    request: Request,
    result_id: str
):

    result = get_result(result_id)


    if not result:

        return HTMLResponse(
            "النتيجة غير موجودة"
        )


    profile = {

        "title": result[1],

        "summary": result[2],

        "strengths": eval(result[3]),

        "thinking":
        "طريقة تفكيرك تعكس أسلوبك الخاص في التعامل مع المواقف.",

        "work":
        "تظهر نقاط قوتك عندما تعمل في بيئة مناسبة لك.",

        "relationships":
        "أسلوبك في العلاقات مرتبط بطريقة فهمك للآخرين.",

        "development":
        "التطوير المستمر يساعدك على تحقيق توازن أفضل."

    }



    return templates.TemplateResponse(
        request=request,
        name="result.html",
        context={
            "profile": profile,
            "result_id": result_id
        }
    )





@app.get("/admin", response_class=HTMLResponse)
async def admin(request: Request):

    stats = get_statistics()


    return templates.TemplateResponse(
        request=request,
        name="admin.html",
        context={
            "stats": stats
        }
    )