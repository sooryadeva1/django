"""Static descriptions of Asthra's four coordinating agents.

This module intentionally holds no execution logic. Asthra's web demo
surfaces what each agent is responsible for; it does not grant shell,
root, or device access from the browser.
"""

AGENTS = {
    'astra': {
        'name': 'Astra',
        'role': 'Think, research, architecture, prompt engineering, planning.',
    },
    'karya': {
        'name': 'Karya',
        'role': 'Execution: coding, terminal, git, builds.',
    },
    'sarva': {
        'name': 'Sarva',
        'role': 'Coordinator: workflow, delegation, scheduling, quality control.',
    },
    'raksha': {
        'name': 'Raksha',
        'role': 'System manager: permissions, backups, diagnostics.',
    },
}
