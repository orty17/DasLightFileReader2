from xml.etree.ElementTree import Element

from Model.Rack.elements.Beam.RackBeam import RackBeam
from Model.Rack.elements.Effect.Effect import Effect
from Model.Rack.elements.FixtureData.FixtureData import FixtureData
from Model.Rack.elements.Preset.Preset import Preset
from Model.Scene import Scene
from Model.rack import Rack
from main import DasLightFile

class Block:
    element: Element

    type_id: int
    block_id: str
    name: str
    index: int
    start: int
    end: int
    position: int
    fade_in: int
    fade_out: int
    speed: int
    allow_loop: bool
    confirm_to_tempo: bool

    scene_id: str
    scene: Scene

    def __init__(self, element: Element, dl: DasLightFile):
        self.element = element

        self.type_id = int(self.element.get('TYPE'))
        self.block_id = self.element.get('DASUID')
        self.name = self.element.get('NAME')
        self.index = int(self.element.get('INDEX'))
        self.start = int(self.element.get('START'))
        self.end = int(self.element.get('END'))
        self.position = int(self.element.get('POSITION'))
        self.fade_in = int(self.element.get('FADEIN'))
        self.fade_out = int(self.element.get('FADEOUT'))
        self.speed = int(self.element.get('SPEED'))
        self.allow_loop = bool(self.element.get('ALLOWLOOP'))
        self.confirm_to_tempo = bool(self.element.get('CONFIRM_TO_TEMPO'))
        self.scene_id = self.element.get('SCENEUID')

        self.scene = dl.find_scene(self.scene_id)


class Timeline:
    element: Element

    timeline_id: str
    name: str
    index: int
    locked: bool
    muted: bool
    folded: bool

    blocks: list[Block]

    def __init__(self, element: Element, dl: DasLightFile):
        self.element = element

        self.timeline_id = self.element.get('DASUID')
        self.name = self.element.get('NAME')
        self.index = int(self.element.get('INDEX'))
        self.locked = bool(self.element.get('DASTLLOCKED'))
        self.muted = bool(self.element.get('DASTLMUTED'))
        self.folded = bool(self.element.get('DASTLFOLDED'))

        for i in self.element.find('BLOCKS').findall('BLOCK'):
            self.blocks.append(Block(i, dl))


class SuperSceneRack(Rack):
    type_name = 'SuperScene'
    grid_bpm: int
    grid_offset: int

    timelines: list[Timeline]

    def __init__(self, element: Element, dl: DasLightFile):
        super().__init__(element, dl)

        self.grid_bpm = int(self.element.get('GRID_BPM'))
        self.grid_offset = int(self.element.get('GRID_OFFSET'))

        for i in self.element.find('TIMELINES').findall('TIMELINE'):
            self.timelines.append(Timeline(i, dl))

