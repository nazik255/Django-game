import random
from django.shortcuts import render, redirect
from .models import Game


def new_code():
    nums = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    random.shuffle(nums)
    code = ""
    for i in range(4):
        code += nums[i]
    return code


def index(request):
    game = Game.objects.first()
    if game is None:
        game = Game.objects.create(
            secret=new_code(),
            history=[],
            win=False
        )

    msg = ""

    if request.method == 'POST':
        if 'reset' in request.POST:
            game.secret = new_code()
            game.history = []
            game.win = False
            game.save()
            return redirect('index')

        user_code = request.POST.get('guess', '')

        if len(user_code) != 4 or not user_code.isdigit():
            msg = "Помилка! Треба ввести 4 цифри."
        else:
            secret = game.secret
            exact = 0
            wrong_place = 0

            for i in range(4):
                if user_code[i] == secret[i]:
                    exact += 1
                elif user_code[i] in secret:
                    wrong_place += 1

            history = list(game.history)
            history.append({
                'num': len(history) + 1,
                'code': user_code,
                'exact': exact,
                'wrong': wrong_place
            })
            game.history = history

            if exact == 4:
                game.win = True

            game.save()

    return render(request, 'index.html', {
        'history': game.history,
        'win': game.win,
        'msg': msg,
        'secret': game.secret
    })