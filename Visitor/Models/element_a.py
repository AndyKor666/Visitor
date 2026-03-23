from Models.element import Element

class ElementA(Element):

    def featureA(self):
        return "Feature 'A' logic executed . . ."

    def accept(self, visitor):
        return visitor.visit_element_a(self)