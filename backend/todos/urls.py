"""
Todo App URLs
-------------
This file defines the URL patterns for the todos app.
It maps URLs to views (which handle the requests).

Each URL pattern explicitly connects:
- HTTP Method → URL Path → View Function
"""

from django.urls import path
from . import views

"""
URL Patterns Mapping
--------------------
Below are all the API endpoints with their corresponding views.
Each path() explicitly shows what function handles each URL.
"""

urlpatterns = [
    # List all todos
    # GET /api/todos/
    path('todos/', views.todo_list, name='todo-list'),

    # Create a new todo
    # POST /api/todos/create/
    path('todos/create/', views.todo_create, name='todo-create'),

    # Get a specific todo by ID
    # GET /api/todos/1/
    path('todos/<int:pk>/', views.todo_retrieve, name='todo-retrieve'),

    # Update entire todo (requires all fields)
    # PUT /api/todos/1/update/
    path('todos/<int:pk>/update/', views.todo_update, name='todo-update'),

    # Partially update todo (only changed fields)
    # PATCH /api/todos/1/partial/
    path('todos/<int:pk>/partial/', views.todo_partial_update, name='todo-partial'),

    # Delete a todo
    # DELETE /api/todos/1/delete/
    path('todos/<int:pk>/delete/', views.todo_destroy, name='todo-destroy'),
]

"""
Understanding the URL Patterns
-------------------------------
<int:pk> - Captures an integer from the URL and passes it as 'pk' parameter

Example:
  URL: /api/todos/5/update/
  → Calls: views.todo_update(request, pk=5)

name='todo-list' - Gives this URL a name for reverse lookups
  (useful for generating URLs in templates or redirects)
"""
