from xml.etree.ElementTree import Element

from Model.Rack.elements.Beam.RackBeam import RackBeam
from Model.Rack.elements.Effect.Effect import Effect
from Model.Rack.elements.Preset.Preset import Preset
from Model.rack import Rack
from main import DasLightFile

class Mapping:
    element: Element

    name: str
    mapping_id: str
    mapping_type: int

    x: int
    y: int
    sx: int
    sy: int
    angle: int
    locked: bool

    def __init__(self, element: Element):
        self.element = element

        self.name = element.get('NAME')
        self.mapping_id = element.get('DASUID')
        self.mapping_type = int(element.get('TYPE'))
        self.x = int(element.get('X'))
        self.y = int(element.get('Y'))
        self.sx = int(element.get('SX'))
        self.sy = int(element.get('SY'))
        self.angle = int(element.get('ANGLE'))
        self.locked = bool(element.get('LOCKED'))

class ColorMappingRack(Rack): # WIP TODO
    type_name = 'ColorMapping'

    effect: Effect
    mapping: Mapping
    presets: list[Preset]
    beams: list[RackBeam]

    def __init__(self, element: Element, dl: DasLightFile):
        super().__init__(element, dl)

        self.effect = Effect(element.find('EFFECT'))
        self.mapping = Mapping(element.find('MAPPING'))

        for preset in self.element.find('PRESETS').findall('PRESET'):
            self.presets.append(Preset(preset, dl))
        for preset in self.element.find('BEAMS').findall('BEAM'):
            self.presets.append(Preset(preset, dl))
