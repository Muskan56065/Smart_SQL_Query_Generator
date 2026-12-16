
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .models import QueryHistory
from .services import generate_sql
from .validators import validate_sql


@login_required(login_url='login')
def generator_dashboard(request):

    generated_sql = ""
    error_message = ""
    question = ""

    if request.method == "POST":

        question = request.POST.get("question", "").strip()

        if not question:
            error_message = "Please enter a question."

        else:
            try:
                generated_sql = generate_sql(question)

                print("RAW GENERATED SQL:", repr(generated_sql))

                is_valid, message = validate_sql(generated_sql)

                if is_valid:
                    QueryHistory.objects.create(
                        user=request.user,
                        question=question,
                        generated_sql=generated_sql,
                        explanation=""
                    )
                else:
                    error_message = message
                    generated_sql = ""

            except Exception as e:
                print("SQL GENERATION ERROR:", repr(e))
                error_message = "Unable to generate SQL. Check the terminal."

    context = {
        "question": question,
        "generated_sql": generated_sql,
        "error_message": error_message,
    }

    return render(request, "generator/dashboard.html", context)


@login_required(login_url='login')
def query_history(request):

    history = QueryHistory.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(
        request,
        "generator/history.html",
        {"history": history}
    )


@login_required(login_url='login')
def generator_settings(request):

    return render(
        request,
        "generator/settings.html"
    )
