from xml.etree.ElementTree import Element


class BaseEffectParam:
    element: Element

    type_id: int
    param_id: int
    _value: int
    name: str

    def __init__(self, element: Element):
        self.element = element

        self.type_id = int(self.element.get('TYPE'))
        self.param_id = int(self.element.get('ID'))
        self._value = int(self.element.get('VAL'))

class EffectParam(BaseEffectParam):
    value: int
    name = 'Specific'

    def __init__(self, element: Element):
        super().__init__(element)
        self.value = self._value


class FadingParam(BaseEffectParam):
    value: bool
    name = 'Fading'

    def __init__(self, element: Element):
        super().__init__(element)

        self.value = bool(self._value)

class FlashParam(EffectParam):
    name = 'Flash'

def get_param(element: Element):
    type_id = int(element.get('TYPE'))
    mapping = [
        BaseEffectParam,
        FadingParam,
        FlashParam,
    ]

    if type_id not in mapping:
        return EffectParam(element)

    return mapping[type_id](element)