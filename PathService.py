from xml.etree.ElementTree import Element
import xml.etree.ElementTree as ET
import base64
import zlib

from Model.fixture import SslLibrary, Fixture


def read_patch(patch_element: Element):
    encoded_data = patch_element.get('DATA')
    decoded_data = decode_patch_data(encoded_data)
    serialized_fixtures: list[Fixture] = []
    fixture_types: list[SslLibrary] = []

    for fixtures in decoded_data.findall('FIXTURES'):
        ssl_library = SslLibrary(fixtures.find('SSLLIBRARY'))
        fixture_types.append(ssl_library)
        for fixture in fixtures.findall('FIXTURE'):
            fx = Fixture(fixture, ssl_library)
            serialized_fixtures.append(fx)

    return [
        serialized_fixtures,
        fixture_types
    ]

def decode_patch_data(encoded_data: str) -> Element:
    decoded_data = base64.b64decode(encoded_data)
    idx = decoded_data.find(b"\x78\x9c")
    if idx == -1:
        idx = decoded_data.find(b"\x78\xda")

    if idx == -1:
        raise ValueError("Kein zlib-Header gefunden")

    decompressed = zlib.decompress(decoded_data[idx:])

    text = decompressed.decode("utf-8", errors="replace")
    return ET.fromstring(text)