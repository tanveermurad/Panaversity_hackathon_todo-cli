# How Claude Code Works in This Project

## Commands
- `spec read <spec>` → Reads a specification
- `spec implement <file>` → Generates or updates code according to spec
- `spec verify` → Ensures code matches specifications

## Workflow
1. Write spec file inside `/specs`
2. Run Claude Code: `spec read 01-add-task.md`
3. Ask Claude Code to implement feature:  
   `spec implement src/services/task_service.py`
4. Claude Code must follow constitution rules and not add features without spec.
