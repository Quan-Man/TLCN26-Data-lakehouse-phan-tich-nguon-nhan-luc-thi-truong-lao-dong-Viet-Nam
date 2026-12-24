from pathlib import Path
import zipfile, json, re
from xml.etree import ElementTree as ET
from PIL import Image
out=Path(__file__).resolve().parent.parent
name='Data_Lakehouse_Bao_Ve_V5_Final_25Slides'
deck=zipfile.ZipFile(out/(name+'.pptx'))
assert deck.testzip() is None
assert len([x for x in deck.namelist() if re.fullmatch('ppt/slides/slide[0-9]+.xml',x)])==25
pdf=(out/(name+'.pdf')).read_bytes()
assert pdf.startswith(b'%PDF') and b'%%EOF' in pdf[-200:]
print('PDF pages:',len(re.findall(rb'/Type\s*/Page\b',pdf)))
rows=json.loads((out/'source/slides.json').read_text(encoding='utf8'))
assert len(rows)==25
notes=(out/'Speaker_Notes.md').read_text(encoding='utf8')
sheet=Image.new('RGB',(2992,1732),'#CBD5E1')
for i,row in enumerate(rows):
    n=ET.fromstring(deck.read(f'ppt/notesSlides/notesSlide{i+1}.xml'))
    assert row['note'] in notes and row['note'] in ''.join(t.text or '' for t in n.findall('.//{*}t'))
    with Image.open(out/'renders'/f'slide_{i+1:02}.png') as im:
        assert im.size==(1920,1080)
        sheet.paste(im.resize((576,324),Image.Resampling.LANCZOS),(16+i%5*596,16+i//5*344))
sheet.save(out/'Slide_Contact_Sheet.png')
print('25 slides, notes and PNGs. Workbooks:',sum(f.endswith('.xlsx') for f in deck.namelist()))
