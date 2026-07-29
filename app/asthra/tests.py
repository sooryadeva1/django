import json

from django.test import TestCase
from django.urls import reverse

from .models import CommandLog


class TerminalViewTests(TestCase):
    def test_renders(self):
        response = self.client.get(reverse('asthra:terminal'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'asthra')


class CommandApiTests(TestCase):
    def post_command(self, command):
        return self.client.post(
            reverse('asthra:command'),
            data=json.dumps({'command': command}),
            content_type='application/json',
        )

    def test_help_command(self):
        response = self.post_command('help')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Available commands', response.json()['output'])

    def test_unknown_command(self):
        response = self.post_command('rm -rf /')
        self.assertEqual(response.status_code, 200)
        self.assertIn('command not found', response.json()['output'])

    def test_agent_lookup(self):
        response = self.post_command('agent sarva')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Coordinator', response.json()['output'])

    def test_logs_command(self):
        self.post_command('whoami')
        self.assertEqual(CommandLog.objects.count(), 1)

    def test_empty_command(self):
        response = self.post_command('   ')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['output'], '')
