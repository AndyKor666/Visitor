from Controller.controller import VisitorController
from View.view import ConsoleView

def main():
    view = ConsoleView()
    controller = VisitorController(view)
    controller.run()

if __name__ == "__main__":
    main()