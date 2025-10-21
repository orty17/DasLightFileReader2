from xml.etree.ElementTree import Element

from Model.Scene import Scene


class Bank:
    element: Element

    bank_id: str
    name: str
    color: str
    collapsed: bool

    scenes: list[Scene]

    def __init__(self, element: Element, dl):
        self.element = element

        self.bank_id = self.element.get('DASUID')
        self.name = self.element.get('NAME')
        self.color = self.element.get('COLOR')
        self.collapsed = bool(self.element.get('COLLAPSED'))

        for i in self.element.findall('SCENE'):
            self.scenes.append(Scene(i.find('SCENE'), dl))
