from xml.etree.ElementTree import Element

from Model.Rack.elements.Beam.RackBeam import RackBeam
from Model.Rack.elements.Effect.Effect import Effect
from Model.Rack.elements.Preset.Preset import Preset
from Model.rack import Rack
from main import DasLightFile


class ChaserRack(Rack):
    type_name = 'Chaser'
    effect: Effect
    presets: list[Preset]
    beams: list[RackBeam]

    def __init__(self, element: Element, dl: DasLightFile):
        super().__init__(element, dl)

        self.effect = Effect(element.find('EFFECT'))

        for preset in self.element.find('PRESETS').findall('PRESET'):
            self.presets.append(Preset(preset, dl))
        for preset in self.element.find('BEAMS').findall('BEAM'):
            self.presets.append(Preset(preset, dl))
