from xml.etree.ElementTree import Element

from Model.Rack.Effect.EffectParam import BaseEffectParam, get_param


class Effect:
    element: Element

    type_id: int
    effect_id: str
    duration: int

    params: list[BaseEffectParam]

    def __init__(self, element: Element):
        self.element = element

        self.type_id = int(self.element.get('TYPE'))
        self.effect_id = self.element.get('ID')
        self.duration = int(self.element.get('DURATION'))

        for param in self.element.find('PARAMS').findall('PARAM'):
            effect_param = get_param(param)
            self.params.append(effect_param)
