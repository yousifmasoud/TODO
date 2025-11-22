from django.test import TestCase, Client
from django.urls import reverse
from django.utils import timezone
from datetime import timedelta
from .models import Todo
from .forms import TodoForm


class TodoModelTest(TestCase):
    """Test cases for the Todo model"""
    
    def test_create_todo(self):
        """Test creating a TODO with all fields"""
        due_date = timezone.now() + timedelta(days=1)
        todo = Todo.objects.create(
            title="Test TODO",
            description="Test description",
            due_date=due_date,
            resolved=False
        )
        self.assertEqual(todo.title, "Test TODO")
        self.assertEqual(todo.description, "Test description")
        self.assertEqual(todo.due_date, due_date)
        self.assertFalse(todo.resolved)
    
    def test_default_resolved_value(self):
        """Test that resolved defaults to False"""
        todo = Todo.objects.create(title="Test TODO")
        self.assertFalse(todo.resolved)
    
    def test_string_representation(self):
        """Test __str__ method returns title"""
        todo = Todo.objects.create(title="My TODO Item")
        self.assertEqual(str(todo), "My TODO Item")
    
    def test_ordering(self):
        """Test TODOs are ordered by creation date (newest first)"""
        todo1 = Todo.objects.create(title="First TODO")
        todo2 = Todo.objects.create(title="Second TODO")
        todo3 = Todo.objects.create(title="Third TODO")
        
        todos = Todo.objects.all()
        self.assertEqual(todos[0], todo3)
        self.assertEqual(todos[1], todo2)
        self.assertEqual(todos[2], todo1)
    
    def test_optional_fields(self):
        """Test that description and due_date can be blank/null"""
        todo = Todo.objects.create(title="Minimal TODO")
        self.assertEqual(todo.description, "")
        self.assertIsNone(todo.due_date)


class TodoViewTest(TestCase):
    """Test cases for TODO views"""
    
    def setUp(self):
        """Set up test client and sample data"""
        self.client = Client()
        self.todo1 = Todo.objects.create(
            title="Test TODO 1",
            description="Description 1"
        )
        self.todo2 = Todo.objects.create(
            title="Test TODO 2",
            description="Description 2",
            resolved=True
        )
    
    def test_todo_list_view(self):
        """Test the list view displays all TODOs"""
        response = self.client.get(reverse('todo_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test TODO 1")
        self.assertContains(response, "Test TODO 2")
        self.assertIn('todos', response.context)
        self.assertEqual(len(response.context['todos']), 2)
    
    def test_create_view_get(self):
        """Test the create view displays empty form"""
        response = self.client.get(reverse('todo_create'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Create")
        self.assertIsInstance(response.context['form'], TodoForm)
    
    def test_create_view_post(self):
        """Test creating a TODO via POST request"""
        data = {
            'title': 'New TODO',
            'description': 'New description',
            'resolved': False
        }
        response = self.client.post(reverse('todo_create'), data)
        self.assertEqual(response.status_code, 302)  # Redirect
        self.assertTrue(Todo.objects.filter(title='New TODO').exists())
    
    def test_edit_view_get(self):
        """Test the edit view displays form with existing data"""
        response = self.client.get(reverse('todo_edit', args=[self.todo1.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Edit")
        self.assertEqual(response.context['form'].instance, self.todo1)
    
    def test_edit_view_post(self):
        """Test updating a TODO via POST request"""
        data = {
            'title': 'Updated TODO',
            'description': 'Updated description',
            'resolved': True
        }
        response = self.client.post(reverse('todo_edit', args=[self.todo1.pk]), data)
        self.assertEqual(response.status_code, 302)  # Redirect
        self.todo1.refresh_from_db()
        self.assertEqual(self.todo1.title, 'Updated TODO')
        self.assertEqual(self.todo1.description, 'Updated description')
        self.assertTrue(self.todo1.resolved)
    
    def test_delete_view_get(self):
        """Test the delete view displays confirmation page"""
        response = self.client.get(reverse('todo_delete', args=[self.todo1.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Confirm Delete")
        self.assertContains(response, self.todo1.title)
    
    def test_delete_view_post(self):
        """Test deleting a TODO via POST request"""
        pk = self.todo1.pk
        response = self.client.post(reverse('todo_delete', args=[pk]))
        self.assertEqual(response.status_code, 302)  # Redirect
        self.assertFalse(Todo.objects.filter(pk=pk).exists())
    
    def test_toggle_resolved(self):
        """Test toggling the resolved status"""
        self.assertFalse(self.todo1.resolved)
        response = self.client.post(reverse('todo_toggle_resolved', args=[self.todo1.pk]))
        self.assertEqual(response.status_code, 302)  # Redirect
        self.todo1.refresh_from_db()
        self.assertTrue(self.todo1.resolved)
        
        # Toggle back
        response = self.client.post(reverse('todo_toggle_resolved', args=[self.todo1.pk]))
        self.todo1.refresh_from_db()
        self.assertFalse(self.todo1.resolved)
    
    def test_404_on_invalid_todo(self):
        """Test that accessing non-existent TODO returns 404"""
        response = self.client.get(reverse('todo_edit', args=[9999]))
        self.assertEqual(response.status_code, 404)


class TodoFormTest(TestCase):
    """Test cases for the TodoForm"""
    
    def test_valid_form(self):
        """Test form with valid data"""
        data = {
            'title': 'Test TODO',
            'description': 'Test description',
            'resolved': False
        }
        form = TodoForm(data=data)
        self.assertTrue(form.is_valid())
    
    def test_invalid_form_missing_title(self):
        """Test form rejects missing required title field"""
        data = {
            'description': 'Test description',
            'resolved': False
        }
        form = TodoForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn('title', form.errors)
    
    def test_form_with_due_date(self):
        """Test form accepts valid datetime for due_date"""
        due_date = timezone.now() + timedelta(days=1)
        data = {
            'title': 'Test TODO',
            'due_date': due_date.strftime('%Y-%m-%dT%H:%M'),
            'resolved': False
        }
        form = TodoForm(data=data)
        self.assertTrue(form.is_valid())
    
    def test_form_optional_fields(self):
        """Test form accepts minimal data (only title)"""
        data = {'title': 'Minimal TODO'}
        form = TodoForm(data=data)
        self.assertTrue(form.is_valid())
