from app.nsd.nsd_binary_reader import (
    NSDBinaryReader,
)
from app.nsd.nsd_block_locator import (
    NSDBlockLocator,
)
from app.nsd.nsd_block_extractor import (
    NSDBlockExtractor,
)


reader = NSDBinaryReader()

data = reader.read(
    "app/sample_data/MSC.DHAN.MSC DHANTIA F.nsd"
)

locator = NSDBlockLocator()

extractor = NSDBlockExtractor()

results = locator.locate_blocks(
    data
)

text_offset = results["TEXT"][0]

block = extractor.extract_after_marker(
    data=data,
    marker_offset=text_offset,
    marker_length=4,
    block_length=2048,
)

decoded = block.decode(
    "latin1",
    errors="ignore",
)

print(decoded)