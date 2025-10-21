from xml.etree.ElementTree import Element

from Model import rack
from Model.Rack.elements.FixtureData.FixtureData import FixtureData
from Model.rack import Rack
from main import DasLightFile

class Scene:
    element: Element

    scene_id: str
    name: str
    color: str
    enable: bool
    visible: bool
    loop_mode: bool
    flash: bool
    speed: float
    phase: float

    fixtureDatas: list[FixtureData] = []
    racks: list[Rack] = []

    def __init__(self, element: Element, dl: DasLightFile):
        self.element = element

        self.scene_id = self.element.get('DASUID')
        self.name = self.element.get('NAME')
        self.color = self.element.get('COLOR')
        self.enable = bool(self.element.get('ENABLE'))
        self.visible = bool(self.element.get('VISIBLE'))
        self.loop_mode = bool(self.element.get('LOOPMODE'))
        self.speed = float(self.element.get('SPEED'))
        self.phase = float(self.element.get('PHASE'))

        for i in self.element.find('FIXTUREDATAS').findall('FIXTUREDATA'):
            self.fixtureDatas.append(FixtureData(i, dl))

        for i in self.element.find('RACKS').findall('RACK'):
            self.racks.append(rack.create(i, dl))