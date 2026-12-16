
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages


def register_view(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Your account has been created successfully!'
            )

            return redirect('login')

    else:

        form = UserCreationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


@login_required
def dashboard_view(request):

    return render(
        request,
        'accounts/dashboard.html'
    )
