"""Entry point for the Todo CLI application."""

from todo_app import TodoApp


def main():
    """Run the Todo CLI application."""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()
