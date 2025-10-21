import xml.etree.ElementTree as ET
from xml.etree.ElementTree import ElementTree

from Model.Bank import Bank
from Model.fixture import SslLibrary, Fixture, FixtureGroup
from PathService import read_patch

class DasLightFile:
    path: str
    document: ElementTree

    fixtures: list[Fixture] = []
    fixtures_types: list[SslLibrary] = []
    groups: list[FixtureGroup] = []

    banks: list[Bank] = []

    def __init__(self, path: str = 'input.dvc'):
        self.path = path
        self.document = ET.parse(self.path)
        self.read_fixtures()


    def read_fixtures(self):
        for patch in self.document.findall('PATCHS'):
            [self.fixtures, self.fixture_types] = read_patch(patch)

    def read_groups(self):
        for group in self.document.find('FIXTUREGROUPS').findall('FIXTUREGROUP'):
            self.groups.append(FixtureGroup(group, self))

    def read_banks(self):
        for bank in self.document.find('SCENES').findall('BANK'):
            self.banks.append(Bank(bank, self))

    def get_fixture(self, fixture_id: str) -> Fixture:
        for fixture in self.fixtures:
            if fixture.fixture_id == fixture_id:
                return fixture
        raise Exception('Fixture not found')

    def find_scene(self, scene_id):
        for bank in self.banks:
            for scene in bank.scenes:
                if scene.scene_id == scene_id:
                    return scene
        raise Exception('Scene not found')


