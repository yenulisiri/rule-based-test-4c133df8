class Todo:
    def __init__(self, title: str="", done: bool=False):
        self.title = title
        self.done = done
    def Todo(self, title):
        pass
    def toggle(self):
        self.done = not self.done
    def isDone(self):
        return self.done
    def getTitle(self):
        return self.title
    def __str__(self):
        status = '✔' if self.done else '○'
        return f"[{status}] {self.title}"

class TodoApp:
    def __init__(self, manager: TodoManager=None, todomanager : uses=None):
        self.manager = manager
        self.todomanager : uses = todomanager : uses
    def TodoApp(self):
        pass
    def start(self):
        try:
            while True:
                self.displayTodos() # Display todos before menu
                self.showMenu()
                choice = self.getIntInput("Enter your choice: ")
                if not self.handleUserChoice(choice):
                    break # Exit if handleUserChoice returns False (e.g., for exit option)
        except KeyboardInterrupt:
            print("\\nApplication terminated gracefully.")
    def showMenu(self):
        print("\\n--- To-Do Application Menu ---")
        print(f"Current Todos: {self.manager.getTodoCount()}")
        print("1. Add New Todo")
        print("2. View All Todos (Current List)")
        print("3. Toggle Todo Status")
        print("4. Remove Todo")
        print("5. Exit")
        print("----------------------------")
    def getInput(self, prompt):
        return input(prompt)
    def getIntInput(self, prompt):
        while True:
            try:
                value = int(input(prompt))
                return value
            except ValueError:
                print("Invalid input. Please enter a number.")
    def displayTodos(self):
        todos = self.manager.getAllTodos()
        if not todos:
            print("No todos found!")
        else:
            print("\\n--- Your Todos ---")
            for i, todo in enumerate(todos):
                print(f"{i+1}. {todo}")
            print("------------------")
    def handleUserChoice(self, choice):
        if choice == 1:
            title = self.getInput("Enter todo title: ")
            if title.strip():
                self.manager.addTodo(title.strip())
                print("Todo added successfully!")
            else:
                print("Todo title cannot be empty.")
        elif choice == 2:
            pass # Todos are displayed automatically before menu
        elif choice == 3:
            if self.manager.getTodoCount() == 0:
                print("No todos to toggle.")
            else:
                index = self.getIntInput("Enter the number of the todo to toggle: ") - 1
                if self.manager.toggleTodo(index):
                    print("Todo status toggled!")
                else:
                    print("Invalid todo index.")
        elif choice == 4:
            if self.manager.getTodoCount() == 0:
                print("No todos to remove.")
            else:
                index = self.getIntInput("Enter the number of the todo to remove: ") - 1
                if self.manager.removeTodo(index):
                    print("Todo removed successfully!")
                else:
                    print("Invalid todo index.")
        elif choice == 5:
            print("Exiting application.")
            return False # Signal to exit
        else:
            print("Invalid choice. Please try again.")
        return True # Continue application loop

class TodoManager:
    def __init__(self, todos: List[Todo]=None, todo : manages=None):
        self.todos = todos
        self.todo : manages = todo : manages
    def TodoManager(self):
        pass
    def addTodo(self, title):
        new_todo = Todo(title)
        self.todos.append(new_todo)
        return new_todo # Returns the newly created todo
    def removeTodo(self, index):
        if 0 <= index < len(self.todos):
            del self.todos[index]
            return True
        return False # Index out of bounds
    def toggleTodo(self, index):
        if 0 <= index < len(self.todos):
            self.todos[index].toggle()
            return True
        return False # Index out of bounds
    def getAllTodos(self):
        return self.todos
    def getPendingTodos(self):
        return [todo for todo in self.todos if not todo.isDone()]
    def getTodoCount(self):
        return len(self.todos)

if __name__ == "__main__":
    todo_manager = TodoManager()
    try:
        todo_app = TodoApp(todo_manager)
    except TypeError:
        todo_app = TodoApp()
    if hasattr(todo_app, 'manager') and getattr(todo_app, 'manager', None) is None:
        setattr(todo_app, 'manager', todo_manager)
    if hasattr(todo_app, 'start') and callable(getattr(todo_app, 'start')):
        todo_app.start()

