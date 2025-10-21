from xml.etree.ElementTree import Element

from Model.Rack.Beam.RackBeam import RackBeam
from main import DasLightFile


class Preset:
    element: Element

    beams: list[RackBeam]

    def __init__(self, element: Element, dl: DasLightFile):
        self.element = element

        for i in self.element.find('BEAMS').findall('BREAM'):
            self.beams.append(RackBeam(i, dl))

