from xml.etree.ElementTree import Element

from Model.fixture import Fixture
from main import DasLightFile


class RackBeam:
    element: Element
    fixture_id: str
    fixture: Fixture
    id_selection: int

    beamId: str

    def __init__(self, element: Element, dl: DasLightFile):
        self.element = element
        self.fixture_id = self.element.get('FIXTURE')
        self.beamId = self.element.get('BEAMID')
        self.id_selection = int(self.element.get('IDSELECTION'))

        self.fixture = dl.get_fixture(self.fixture_id)
