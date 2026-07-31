"""Whitelisted commands the terminal can run.

Every handler is pure and side-effect free (aside from the CommandLog
entry the view writes). There is no shell, ADB, or filesystem access
here — that is a deliberate boundary for the web demo.
"""

from django.utils import timezone

from .agents import AGENTS

HELP_TEXT = """Available commands:
  help              show this message
  agents            list the four Asthra agents
  agent <name>      show details for one agent
  whoami            show the current session identity
  time              show the current server time
  echo <text>       print text back
  about             what Asthra AI is
  clear             clear the terminal screen"""


def cmd_help(args, request):
    return HELP_TEXT


def cmd_agents(args, request):
    lines = [f"{a['name']:<8} {a['role']}" for a in AGENTS.values()]
    return '\n'.join(lines)


def cmd_agent(args, request):
    if not args:
        return 'usage: agent <name>'
    key = args[0].lower()
    agent = AGENTS.get(key)
    if not agent:
        return f"unknown agent '{args[0]}'. try: agents"
    return f"{agent['name']}\n{agent['role']}"


def cmd_whoami(args, request):
    user = request.user
    if user.is_authenticated:
        return user.username
    return 'guest'


def cmd_time(args, request):
    return timezone.now().strftime('%Y-%m-%d %H:%M:%S UTC')


def cmd_echo(args, request):
    return ' '.join(args)


def cmd_about(args, request):
    return (
        'Asthra AI — terminal-first workspace.\n'
        'This is a scaled-down web demo: command palette + terminal UI,\n'
        'backed by a small whitelisted command set. No shell/root/ADB access.'
    )


COMMANDS = {
    'help': cmd_help,
    'agents': cmd_agents,
    'agent': cmd_agent,
    'whoami': cmd_whoami,
    'time': cmd_time,
    'echo': cmd_echo,
    'about': cmd_about,
}


def run_command(raw, request):
    raw = raw.strip()
    if not raw:
        return ''
    parts = raw.split()
    name, args = parts[0].lower(), parts[1:]
    handler = COMMANDS.get(name)
    if not handler:
        return f"asthra: command not found: {name} (try 'help')"
    return handler(args, request)
