from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskViewsTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse('task_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'tasks/task_list.html')

    def test_post_creates_a_trimmed_task(self):
        response = self.client.post(reverse('task_list'), {'title': '  Finish README  '})
        self.assertRedirects(response, reverse('task_list'))
        task = Task.objects.get()
        self.assertEqual(task.title, 'Finish README')
        self.assertFalse(task.completed)

    def test_post_with_only_spaces_does_not_create_a_task(self):
        self.client.post(reverse('task_list'), {'title': '   '})
        self.assertEqual(Task.objects.count(), 0)

    def test_toggle_changes_completion_status(self):
        task = Task.objects.create(title='Test task')
        response = self.client.post(reverse('toggle_task', args=[task.pk]))
        task.refresh_from_db()
        self.assertRedirects(response, reverse('task_list'))
        self.assertTrue(task.completed)

    def test_delete_removes_a_task(self):
        task = Task.objects.create(title='Remove me')
        response = self.client.post(reverse('delete_task', args=[task.pk]))
        self.assertRedirects(response, reverse('task_list'))
        self.assertFalse(Task.objects.filter(pk=task.pk).exists())

# Create your tests here.
