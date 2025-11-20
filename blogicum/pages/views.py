from django.shortcuts import render


def about(request):
    """
    Отображает страницу «О сайте».

    Args:
        request: HTTP-запрос.

    Returns:
        HttpResponse: Страница с информацией о сайте.
    """
    return render(request, 'pages/about.html')


def rules(request):
    """
    Отображает страницу «Правила».

    Args:
        request: HTTP-запрос.

    Returns:
        HttpResponse: Страница с правилами сайта.
    """
    return render(request, 'pages/rules.html')
