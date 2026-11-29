# Task Table Sketch

Mapping: Class = Table, Field = Column, Object (instance) = Row.

## Table Schema: `tasks_task`

| Column Name | Django Field Type | Constraints / Options | Description |
|---|---|---|---|
| `id` | `BigAutoField` | Primary Key, Auto Increment | Unique record identifier |
| `title` | `CharField` | max_length=100 | Brief title of the task |
| `description` | `TextField` | blank=True | Optional detailed notes |
| `due_date` | `DateField` | null=True, blank=True | Target completion date |
| `priority` | `CharField` | max_length=10, choices | Priority: 'Low', 'Medium', 'High' |
| `done` | `BooleanField` | default=False | Completion status (True/False) |
| `image` | `ImageField` | upload_to='tasks/', blank=True | Optional attached image file |
| `created` | `DateTimeField` | auto_now_add=True | Timestamp when task was created |

## Example Data Rows

| id | title | description | due_date | priority | done | image | created |
|---|---|---|---|---|---|---|---|
| 1 | Complete Week 2 Lab | Finish ModelForm and views | 2026-12-01 | High | False | tasks/lab.png | 2026-11-29 10:00:00 |
| 2 | Buy groceries | Milk, bread, and eggs | 2026-11-30 | Medium | True | | 2026-11-29 11:30:00 |
| 3 | Read Django docs | Study querysets and forms | 2026-12-05 | Low | False | tasks/docs.jpg | 2026-11-29 12:15:00 |
