# Django ORM Shell Practice (Week 2)

Launch the interactive Django shell:
```bash
python manage.py shell
```

---

### 1. Import Model
```python
from tasks.models import Task
```
*SQL Note:* No SQL is executed here; this simply imports the Python class.

---

### 2. Create 3 Records

```python
# Record 1
task1 = Task.objects.create(
    title='Finish Django assignment',
    description='Build the Week 2 task manager project',
    priority='High',
    done=False
)
```
*SQL Note:* Runs `INSERT INTO tasks_task (title, description, priority, done, ...) VALUES ('Finish Django assignment', ...);`.

```python
# Record 2
task2 = Task.objects.create(
    title='Submit weekly report',
    description='Fill out the progress form on student portal',
    priority='Medium',
    done=False
)
```
*SQL Note:* Runs `INSERT INTO tasks_task (title, description, priority, done, ...) VALUES ('Submit weekly report', ...);`.

```python
# Record 3
task3 = Task.objects.create(
    title='Install Python 3.12 and Django',
    description='Set up local dev environment',
    priority='Low',
    done=True
)
```
*SQL Note:* Runs `INSERT INTO tasks_task (title, description, priority, done, ...) VALUES ('Install Python 3.12 and Django', ...);`.

---

### 3. Filter Pending Tasks (`done=False`)

```python
pending_tasks = Task.objects.filter(done=False)
list(pending_tasks)
```
*SQL Note:* Runs `SELECT * FROM tasks_task WHERE done = 0;`.

---

### 4. Retrieve Record by Primary Key (`get(id=1)`)

```python
task = Task.objects.get(id=1)
print(task.title)
```
*SQL Note:* Runs `SELECT * FROM tasks_task WHERE id = 1 LIMIT 21;`.

---

### 5. Update Record Using `save()`

```python
task.done = True
task.save()
```
*SQL Note:* Runs `UPDATE tasks_task SET done = 1, title = 'Finish Django assignment', ... WHERE id = 1;`.

---

### 6. Delete Record Using `delete()`

```python
task_to_remove = Task.objects.get(id=3)
task_to_remove.delete()
```
*SQL Note:* Runs `DELETE FROM tasks_task WHERE id = 3;`.
