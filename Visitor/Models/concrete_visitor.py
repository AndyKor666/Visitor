from Models.visitor import Visitor

class ConcreteVisitor(Visitor):

    def visit_element_a(self, element):
        return f"[Visitor] Processing ElementA -> {element.featureA()}"

    def visit_element_b(self, element):
        return f"[Visitor] Processing ElementB -> {element.featureB()}"