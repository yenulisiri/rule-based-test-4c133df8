import unittest
from unittest.mock import patch, MagicMock, call
from main import Todo, TodoApp, TodoManager


class TestTodo(unittest.TestCase):
    def test_todo_creation(self):
        todo = Todo("Buy groceries")
        self.assertEqual(todo.title, "Buy groceries")
        self.assertFalse(todo.done)

    def test_todo_toggle(self):
        todo = Todo("Pay bills")
        todo.toggle()
        self.assertTrue(todo.done)
        todo.toggle()
        self.assertFalse(todo.done)

    def test_todo_is_done(self):
        todo = Todo("Walk the dog", True)
        self.assertTrue(todo.isDone())
        todo = Todo("Read a book", False)
        self.assertFalse(todo.isDone())

    def test_todo_get_title(self):
        todo = Todo("Clean the house")
        self.assertEqual(todo.getTitle(), "Clean the house")

    def test_todo_str_representation(self):
        todo_done = Todo("Task 1", True)
        todo_pending = Todo("Task 2", False)
        self.assertEqual(str(todo_done), "[] Task 1")
        self.assertEqual(str(todo_pending), "[] Task 2")


class TestTodoManager(unittest.TestCase):
    def setUp(self):
        self.manager = TodoManager(todos=[])

    def test_add_todo(self):
        todo = self.manager.addTodo("Do laundry")
        self.assertEqual(self.manager.getTodoCount(), 1)
        self.assertEqual(todo.title, "Do laundry")
        self.assertFalse(todo.done)

    def test_remove_todo(self):
        self.manager.addTodo("Wash car")
        self.assertTrue(self.manager.removeTodo(0))
        self.assertEqual(self.manager.getTodoCount(), 0)
        self.assertFalse(self.manager.removeTodo(0))

    def test_toggle_todo(self):
        self.manager.addTodo("Study for exam")
        self.assertTrue(self.manager.toggleTodo(0))
        self.assertTrue(self.manager.getAllTodos()[0].done)
        self.assertFalse(self.manager.toggleTodo(1))

    def test_get_all_todos(self):
        self.manager.addTodo("Grocery Shopping")
        self.manager.addTodo("Book Appointment")
        todos = self.manager.getAllTodos()
        self.assertEqual(len(todos), 2)
        self.assertEqual(todos[0].title, "Grocery Shopping")
        self.assertEqual(todos[1].title, "Book Appointment")

    def test_get_pending_todos(self):
        self.manager.addTodo("Buy Milk")
        self.manager.addTodo("Pay Bills")
        self.manager.toggleTodo(0)
        pending_todos = self.manager.getPendingTodos()
        self.assertEqual(len(pending_todos), 1)
        self.assertEqual(pending_todos[0].title, "Pay Bills")

    def test_get_todo_count(self):
        self.assertEqual(self.manager.getTodoCount(), 0)
        self.manager.addTodo("Water Plants")
        self.assertEqual(self.manager.getTodoCount(), 1)


class TestTodoApp(unittest.TestCase):
    def setUp(self):
        self.manager = TodoManager(todos=[])
        self.app = TodoApp(self.manager)

    @patch("main.TodoApp.displayTodos")
    @patch("main.TodoApp.showMenu")
    @patch("main.TodoApp.getIntInput", side_effect=[5])
    def test_start_exit_option(self, mock_get_int_input, mock_show_menu, mock_display_todos):
        self.app.start()
        mock_get_int_input.assert_called_once_with("Enter your choice: ")
        mock_show_menu.assert_called_once()
        mock_display_todos.assert_called_once()

    @patch("main.TodoApp.getInput")
    @patch("main.TodoApp.getIntInput", return_value=1)
    @patch("main.TodoApp.displayTodos")
    @patch("main.TodoApp.showMenu")
    def test_handle_user_choice_add_todo(self, mock_show_menu, mock_display_todos, mock_get_int_input, mock_get_input):
        mock_get_input.return_value = "New Task"
        self.app.handleUserChoice(1)
        self.assertEqual(self.manager.getTodoCount(), 1)
        self.assertEqual(self.manager.getAllTodos()[0].title, "New Task")
        mock_get_input.assert_called_once_with("Enter todo title: ")

        mock_get_input.return_value = "   "
        self.app.manager.todos = []
        self.app.handleUserChoice(1)
        self.assertEqual(self.manager.getTodoCount(), 0)

    @patch("main.TodoApp.getIntInput", return_value=3)
    def test_handle_user_choice_toggle_todo(self, mock_get_int_input):
        self.manager.addTodo("Task to Toggle")
        self.app.handleUserChoice(3)
        mock_get_int_input.assert_called_once_with("Enter the number of the todo to toggle: ")
        self.assertTrue(self.manager.getAllTodos()[0].done)

        self.app.manager.todos = []
        with patch('builtins.print') as mock_print:
            self.app.handleUserChoice(3)
            mock_print.assert_called_with("No todos to toggle.")

        self.manager.addTodo("Task to Toggle")
        with patch('builtins.print') as mock_print:
            mock_get_int_input.return_value = 2
            self.app.handleUserChoice(3)
            mock_print.assert_called_with("Invalid todo index.")

    @patch("main.TodoApp.getIntInput", return_value=4)
    def test_handle_user_choice_remove_todo(self, mock_get_int_input):
        self.manager.addTodo("Task to Remove")
        self.app.handleUserChoice(4)
        mock_get_int_input.assert_called_once_with("Enter the number of the todo to remove: ")
        self.assertEqual(self.manager.getTodoCount(), 0)

        self.app.manager.todos = []
        with patch('builtins.print') as mock_print:
            self.app.handleUserChoice(4)
            mock_print.assert_called_with("No todos to remove.")

        self.manager.addTodo("Task to Remove")
        with patch('builtins.print') as mock_print:
            mock_get_int_input.return_value = 2
            self.app.handleUserChoice(4)
            mock_print.assert_called_with("Invalid todo index.")

    @patch("builtins.input", side_effect=["1", "Test Todo", "5"])
    def test_full_app_workflow(self, mock_input):
        with patch('builtins.print') as mock_print:
            self.app.start()
            calls = [call('\n--- To-Do Application Menu ---'),
                     call(f'Current Todos: {self.app.manager.getTodoCount()}'),
                     call('1. Add New Todo'),
                     call('2. View All Todos (Current List)'),
                     call('3. Toggle Todo Status'),
                     call('4. Remove Todo'),
                     call('5. Exit'),
                     call('----------------------------'),
                     call('Todo added successfully!'),
                     call('Exiting application.')
                     ]
            mock_print.assert_has_calls(calls)
            self.assertEqual(self.app.manager.getTodoCount(), 1)
            self.assertEqual(self.app.manager.getAllTodos()[0].title, "Test Todo")

    @patch('builtins.input', side_effect=['2', '5'])
    def test_display_todos_empty_list(self, mock_input):
        with patch('builtins.print') as mock_print:
            self.app.start()
            mock_print.assert_called_with("No todos found!")

    def test_get_int_input_valid(self):
        with patch('builtins.input', return_value='5'):
            result = self.app.getIntInput("Enter a number: ")
            self.assertEqual(result, 5)

    def test_get_int_input_invalid(self):
        with patch('builtins.input', side_effect=['abc', '10']), patch('builtins.print') as mock_print:
            result = self.app.getIntInput("Enter a number: ")
            self.assertEqual(result, 10)
            mock_print.assert_called_with("Invalid input. Please enter a number.")

    def test_displayTodos_with_todos(self):
        self.app.manager.addTodo("Test Todo 1")
        self.app.manager.addTodo("Test Todo 2")

        with patch('builtins.print') as mock_print:
            self.app.displayTodos()
            calls = [call("\n--- Your Todos ---"),
                     call("1. [] Test Todo 1"),
                     call("2. [] Test Todo 2"),
                     call("------------------")]
            mock_print.assert_has_calls(calls)

    def test_getInput(self):
        with patch('builtins.input', return_value='test input') as mock_input:
            result = self.app.getInput("Enter text: ")
            self.assertEqual(result, "test input")
            mock_input.assert_called_once_with("Enter text: ")

    @patch("main.TodoApp.getInput")
    @patch("main.TodoApp.getIntInput")
    @patch("main.TodoApp.displayTodos")
    @patch("main.TodoApp.showMenu")
    def test_handle_user_choice_invalid_choice(self, mock_show_menu, mock_display_todos, mock_get_int_input, mock_get_input):
      mock_get_int_input.return_value = 99
      with patch('builtins.print') as mock_print:
        self.assertTrue(self.app.handleUserChoice(99))
        mock_print.assert_called_with("Invalid choice. Please try again.")

if __name__ == '__main__':
    unittest.main()