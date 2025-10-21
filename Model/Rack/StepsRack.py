from xml.etree.ElementTree import Element

from Model.Rack.elements.Beam.RackBeam import RackBeam
from Model.Rack.elements.Effect.Effect import Effect
from Model.Rack.elements.FixtureData.FixtureData import FixtureData
from Model.Rack.elements.Preset.Preset import Preset
from Model.rack import Rack
from main import DasLightFile

class Step:
    element: Element
    fixture_datas: list[FixtureData]
    wait_time: int
    fade_time: int

    def __init__(self, element: Element, dl: DasLightFile):
        self.element = element

        self.fade_time = int(self.element.get('FADETIME'))
        self.wait_time = int(self.element.get('WAITTIME'))

        for i in self.element.find('FIXTUREDATAS').findall('FIXTUREDATA'):
            self.fixture_datas.append(FixtureData(i, dl))


class StepsRack(Rack):
    type_name = 'Steps'

    steps: list[Step]

    def __init__(self, element: Element, dl: DasLightFile):
        super().__init__(element, dl)

        for i in self.element.find('STEPS').findall('STEP'):
            self.steps.append(Step(i, dl))

