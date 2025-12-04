# Spec 01 — Add Task

## Summary
User can add a task with `title` and `description`.

## Requirements
- Task must have:
  - id (auto-increment)
  - title (string)
  - description (string)
  - completed (bool, default false)
- App must ask user for:
  - Title
  - Description
- Store task in memory list
- After adding, the system prints "Task added successfully!"

## Acceptance Criteria
- Adding a task increases the total count
- Task IDs should not repeat
