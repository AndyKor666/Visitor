from Models.element import Element

class ElementB(Element):

    def featureB(self):
        return "Feature 'B' logic executed"

    def accept(self, visitor):
        return visitor.visit_element_b(self)