from Models.element_a import ElementA
from Models.element_b import ElementB
from Models.concrete_visitor import ConcreteVisitor

class VisitorController:

    def __init__(self, view):
        self.view = view

    def run(self):

        elements = [
            ElementA(),
            ElementB(),
            ElementA(),
            ElementB()
        ]

        visitor = ConcreteVisitor()

        results = []

        for element in elements:
            result = element.accept(visitor)
            results.append(result)

        self.view.show(results)