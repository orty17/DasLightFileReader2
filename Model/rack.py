from xml.etree.ElementTree import Element

from Model.Rack.ChaserRack import ChaserRack
from Model.Rack.ColorMappingRack import ColorMappingRack
from Model.Rack.MappingRack import MappingRack
from Model.Rack.StepsRack import StepsRack
from Model.Rack.SuperSceneRack import SuperSceneRack
from main import DasLightFile


class Rack:
    element: Element
    expand: bool

    type_id: int
    type_name: str

    def __init__(self, element: Element, dl: DasLightFile):
        self.element = element
        self.expand = bool(self.element.get('EXPAND_RACK'))
        self.type_id = int(self.element.get('TYPE'))


def create(rack: Element, dl: DasLightFile) -> Rack:
    rack_type = rack.get('type')
    mapping = [
        Rack,
        SuperSceneRack,
        Rack,
        ChaserRack,
        Rack,
        ColorMappingRack,
        MappingRack,
        Rack,
        Rack,
        StepsRack
    ]

    if len(mapping) <= int(rack_type):
        return Rack(rack, dl)

    return mapping[int(rack_type)](rack, dl)
