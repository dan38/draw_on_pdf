import csv

from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfbase import pdfmetrics
import io

def draw_string(x, y, text):

    # Create a PDF in memory with the text
    packet = io.BytesIO()
    can = canvas.Canvas(packet, pagesize=letter)

    font_name = "DejaVu"
    font_size = 20

    can.setFont(font_name, font_size)

    #can.setFillColor(colors.red)
    can.setFillColor(colors.HexColor('#FFA500'))
    can.drawString(x, y, text)

    # Get the 'face' object for the font
    face = pdfmetrics.getFont(font_name).face

    # Calculate actual pixels/points 
    # (Face metrics are usually based on a 1000-unit scale)
    ascent = (face.ascent * font_size) / 1000.0
    descent = (face.descent * font_size) / 1000.0  # Usually a negative number
    total_height = ascent - descent

    width = stringWidth(text, font_name, font_size)
    can.line(x,         y + descent,
             x + width, y + descent)

    can.setStrokeColor(colors.blue)
    can.setFillColor(colors.yellow)
    can.rect(x, y, 4, 5, stroke=1, fill=1)

    can.save()

    # Move to the beginning of the StringIO buffer
    packet.seek(0)
    overlay_pdf = PdfReader(packet)

    return overlay_pdf


def add_text_to_page(input_pdf, output_pdf, text, x, y):
    """
    Add text at a specific location on a given page of a PDF.

    :param input_pdf: Path to the input PDF file
    :param output_pdf: Path to the output PDF file
    :param text: Text to add
    :param x: X-coordinate (points)
    :param y: Y-coordinate (points)
    """
    # Read the original PDF
    reader = PdfReader(input_pdf)
    writer = PdfWriter()



    # Add the rest of the pages unchanged
    for i, p in enumerate(reader.pages):
        # Merge the overlay onto the target page
        page = reader.pages[i]

        overlay_pdf = draw_string(x, y, f"{text} for page {i}")
        page.merge_page(overlay_pdf.pages[0])
            
        writer.add_page(p)

    # Write the output PDF
    with open(output_pdf, "wb") as f_out:
        writer.write(f_out)

class Write_to_PDF:
    def __init__(self):
        pass

    def get_val_from_dict(self, dic, key, default_val):
        if key in dic and len(dic[key]) > 0:
            return dic[key]
        else:
            return default_val

    def get_val(self, ar, pos, default_val):
        if len(ar[pos]) > 0:
            return ar[pos]
        else:
            return default_val

    def read_csv(self, input_csv):
        print("Reading data from {}".format(input_csv))
        line_number = 1
        headings = {}

        field_dict = {}

        with open(input_csv, "r") as in_csv:
            reader = csv.reader(in_csv)

            for fields in reader:
                #fields = line.split(",")
                line_number+=1
                if "key" == fields[0]:
                    for ii in range(0, len(fields)):
                        if len(fields[ii].strip()) == 0:
                            headings["column_" + str(ii)] = ii
                        else:
                            headings[fields[ii].strip()] = ii
                    continue
                

                entries = {}
                entries["xpos"] = self.get_val(fields, headings["xpos"], "")
                entries["ypos"] = self.get_val(fields, headings["ypos"], "")
                entries["Page"] = self.get_val(fields, headings["Page"], "-1")
                entries["font_size"] = self.get_val(fields, headings["font"], "")
                
                if fields[headings["modifier"]].strip() == "plus":
                    entries["value"] = "+" + fields[headings["value"]]
                else:
                    entries["value"] = fields[headings["value"]]

                entries["modifier"] = self.get_val(fields, headings["modifier"], "").strip()

                field_dict[fields[0]] = entries

        return field_dict 


    def read_csv_old(self, input_csv):
        print("Reading data from {}".format(input_csv))

        line_number = 1
        headings = {}
        locations = {}
        page = {}
        font_sizes = {}
        values = {}
        modifiers = {}

        with open(input_csv, "r") as in_csv:
            reader = csv.reader(in_csv)

            for fields in reader:
                #fields = line.split(",")
                line_number+=1
                if "key" == fields[0]:
                    for ii in range(0, len(fields)):
                        if len(fields[ii].strip()) == 0:
                            headings["column_" + str(ii)] = ii
                        else:
                            headings[fields[ii].strip()] = ii
                    continue

                # key,font,xpos,ypos,value

                # locations, font_sizes, values
                
                import pdb; pdb.set_trace()

                if len(fields[headings["xpos"]]) > 0 and len(fields[headings["ypos"]]) > 0:
                    locations[fields[0]] = (fields[headings["xpos"]], fields[headings["ypos"]])

                if len(fields[headings["Page"]]) > 0:
                    page[fields[0]] = fields[headings["Page"]]

                if len(fields[1]) > 0:
                    font_sizes[fields[0]] = fields[headings["font"]]

                if fields[headings["modifier"]].strip() == "plus":
                    values[fields[0]] = "+" + fields[4]
                else:
                    values[fields[0]] = fields[4]

                modifiers[fields[0]] = fields[headings["modifier"]].strip()
        return locations, page, values, font_sizes



    def draw_string(self, canvas, x, y, text):
        pass

    def draw_items(self, can, field_db, draw_coordinates = False):

        font_name = "DejaVu"
        font_size = 20

        pdfmetrics.registerFont(TTFont(font_name, 'DejaVuSans.ttf'))
        can.setFont(font_name, font_size)

        #can.setFillColor(colors.red)
        #can.setFillColor(colors.HexColor('#FFA500'))
        can.setStrokeColor(colors.yellow)
        can.setFillColor(colors.blue)

        for k, field_info in field_db.items():

            # new label indent sub1
            modifiers = self.get_val_from_dict(field_info, "modifier", "")

            font_size = float(self.get_val_from_dict(field_info, "font_size", 24))

            val = self.get_val_from_dict(field_info, "value", "")

            #if val == "":
            #    print(f"{k} has no value")

            try:

                if "slot" in modifiers:
                    val = str(val) + " " * 16 + "☐" * int(val)

                if "indent" in modifiers:
                    val = " " * 4 + str(val) 

                if "sub1" in modifiers:
                    font_size = font_size - 2
                    val = " " * 4 + str(val)


                font_size = font_size * .5
                factor = 19.1

                xa = float(field_info["xpos"]) * factor
                fudge = 5
                ya = 792 - float(field_info["ypos"]) * factor - fudge
                if isinstance(val, str) and len(val.strip()) > 0:
                    print(f"{xa:5.2f},{ya:5.2f}:{k} {val}")
                can.setFont(font_name, font_size)
                if draw_coordinates:
                    val = f"({field_info['xpos']}, {field_info['ypos']}): {val}"
                can.drawString(xa, ya, val)
            except Exception as e:
                print(f"**** Error {e} with {k}:{field_info}")

        can.save()
       
    def draw_it(self, data, input_pdf_file, output_pdf_file, field_hints = True):

        # Read the original PDF
        reader = PdfReader(input_pdf_file)
        output_pdf = PdfWriter()
        
        # Create a PDF in memory with the text

        print("Output to {}".format(output_pdf_file))
        for i, p in enumerate(reader.pages):
            # Merge the overlay onto the target page

            page_data = {k: v for k, v in data.items() if int(v["Page"])==i+1}
            if len(page_data) > 0:
                packet = io.BytesIO()
                can = canvas.Canvas(packet, pagesize=letter)
                self.draw_items(can, page_data, field_hints)

                packet.seek(0)
                overlay_pdf = PdfReader(packet)

                p.merge_page(overlay_pdf.pages[0])
            # keep original pages too 
            output_pdf.add_page(p)

        # Write the output PDF
        with open(output_pdf_file, "wb") as f_out:
            output_pdf.write(f_out)


if __name__ == "__main__":
    input_file = "zv4.1.csv"
    input_base_file = "char_sheet.pdf"

    output_file = "z_char_sheet.pdf"


    pdf = Write_to_PDF()
    data = pdf.read_csv(input_file)

    pdf.draw_it(data, input_base_file, output_file, field_hints = False)
    
    output_file = "z_char_sheet-debug.pdf"
    pdf.draw_it(data, input_base_file, output_file, field_hints = True)

    #add_text_to_page("char_sheet.pdf", "test_output.pdf", "Hello", 10, 20)
