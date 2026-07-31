import json

from django.http import JsonResponse, HttpResponseBadRequest
from django.views import View
from django.views.decorators.csrf import ensure_csrf_cookie
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView

from .commands import run_command
from .models import CommandLog


@method_decorator(ensure_csrf_cookie, name='dispatch')
class TerminalView(TemplateView):
    template_name = 'asthra/terminal.html'


class CommandView(View):
    def post(self, request, *args, **kwargs):
        try:
            payload = json.loads(request.body or b'{}')
        except json.JSONDecodeError:
            return HttpResponseBadRequest('invalid json')

        command = (payload.get('command') or '').strip()
        if not command:
            return JsonResponse({'output': ''})

        output = run_command(command, request)
        agent = command.split()[0].lower()
        CommandLog.objects.create(command=command, agent=agent, output=output)

        return JsonResponse({'output': output})
