from xml.etree.ElementTree import Element

from main import DasLightFile


class FixtureBeam:
    element: Element

    index: int
    pos_x: int
    pos_y: int

    def __init__(self, element: Element):
        self.element = element

        self.index = int(self.element.get('INDEX'))
        self.pos_x = int(self.element.get('POSX'))
        self.pos_y = int(self.element.get('POSY'))

class SslLibrary:
    element: Element

    name: str
    group: str
    ssl_name: str
    ssl_version: str

    def __init__(self, element: Element):
        self.element = element

        self.ssl_name = self.element.get('SSLNAME')
        [self.group, name] = self.ssl_name.split('/')
        [self.name, self.ssl_version] = self.name.split('.')

class Fixture:
    element: Element

    fixture_id: str
    name: str
    index: int
    address: int
    universe: int
    group_ids: list[str]

    beam: FixtureBeam
    ssl_library: SslLibrary

    def __init__(self, element: Element, ssl_library: SslLibrary):
        self.element = element
        self.ssl_library = ssl_library

        self.fixture_id = self.element.get('DASUID')
        self.name = self.element.get('NAME')
        self.index = int(self.element.get('INDEX'))
        self.address = int(self.element.get('ADDRESS'))
        self.universe = int(self.element.get('UNIVERSE'))

        self.beam = FixtureBeam(element.find('BEAM'))

class FixtureGroup:
    element: Element

    group_id: str
    name: str
    fixture_ids: list[str]
    fixtures: list[Fixture]

    def __init__(self, element: Element, dl: DasLightFile):
        self.element = element

        self.group_id = self.element.get('DASUID')
        self.name = self.element.get('NAME')

        fixture_ids = self.element.findall('FIXTURE')
        for fixture_id in fixture_ids:
            self.fixture_ids.append(fixture_id.get('DASUID'))

        self.get_fixtures(dl.fixtures)

    def get_fixtures(self, fixtures: list[Fixture]):
        for fixture in fixtures:
            if fixture.fixture_id in self.fixture_ids:
                self.fixtures.append(fixture)
                fixture.group_ids.append(self.group_id)

            if len(self.fixtures) >= len(self.fixture_ids):
                return
