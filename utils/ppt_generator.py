from pptx import Presentation
from io import BytesIO


def create_ppt_fast(slides):

    prs = Presentation()

    for slide_data in slides:
        slide_layout = prs.slide_layouts[1]
        slide = prs.slides.add_slide(slide_layout)
        slide.shapes.title.text = slide_data["title"]
        slide.placeholders[1].text = "\n".join(slide_data["points"])

    ppt_io = BytesIO()
    prs.save(ppt_io)
    ppt_io.seek(0)

    return ppt_io