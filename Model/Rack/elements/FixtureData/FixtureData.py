from xml.etree.ElementTree import Element

from Model.fixture import Fixture
from main import DasLightFile


class FixtureData:
    element: Element

    fixture_id: str
    fixture: Fixture

    data = str

    def __init__(self, element: Element, dl: DasLightFile):
        self.element = element

        self.fixture_id = element.get('FIXTURE')
        self.data = element.get('DATA')
        self.find_fixture(dl)

    def find_fixture(self, dl: DasLightFile):
        for i in dl.fixtures:
            if i.fixture_id == self.fixture_id:
                self.fixture = i
            return
