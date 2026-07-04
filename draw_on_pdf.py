import csv
from datetime import datetime
import ast
import sys

from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfbase import pdfmetrics
import io

def xxdraw_string(x, y, text):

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

    can.setStrokeColor(colors.navy)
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

    def parse_params(self, s):
        node = ast.parse(s, mode='eval').body
        if not isinstance(node, ast.Call):
            # raise ValueError("Not a function call")
            import pdb; pdb.set_trace()

        func_name = node.func.id

        #func_args = [ast.literal_eval(a) for a in node.args]
        func_args = []
        for x in node.args:
            if isinstance(x, ast.Name):
                func_args.append(x.id)
            else:
                func_args.append(ast.literal_eval(x))
        return func_name, func_args

    def check_for_modifier(self, key, modifiers):
        if key in modifiers:
            item = [x for x in modifiers.split(",") if key in x]
            if len(item) > 1:
                print(f"Multiple modifier: {key} found, only first one applied")
            if "(" in item[0] and ")" in item[0]:
                mod_name, mod_params = self.parse_params(item[0])
            else:
                return []
            if mod_name != key:
                raise ValueError(f"modifier name did not match {key} != {mod_name}")
            return mod_params
        else:
            return None

    def test_check_for_modifier(self):
        str1 = ""
        str2 = "indent"
        str3 = "indent,func(10)"
        str4 = "func(asdf)"

        assert self.check_for_modifier("indent", str1) == None, "Non-existant params not working"
        assert self.check_for_modifier("indent", str2) == [], "Non-existant params not working"
        assert self.check_for_modifier("indent", str3) == [], "Non-existant params not working"
        assert self.check_for_modifier("indent", str4) == None, "Non-existant params not working"
        assert self.check_for_modifier("func", str1) == None, "Non-existant params not working"
        assert self.check_for_modifier("func", str2) == None, "Non-existant params not working"
        assert self.check_for_modifier("func", str3) == [10], "Non-existant params not working"
        assert self.check_for_modifier("func", str4) == ['asdf'], "Non-existant params not working"

    def parse_color(self, str_color, default_color):
        str_color = str_color.strip()
        if str_color.startswith("#"):
            return colors.HexColor(str_color)
        return getattr(colors, str_color, default_color)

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


    def draw_string(self, canvas, x, y, text):
        pass

    def draw_footer(self, can, tbd):
        font_name = "ComicSans"
        font_size = 6

        pdfmetrics.registerFont( TTFont(font_name, "/mnt/c/Windows/Fonts/comic.ttf"))

        can.setFont(font_name, font_size)
        can.setStrokeColor(colors.yellow)
        can.setFillColor(colors.navy)
        x = 10
        y = 10
        can.drawString(x, y, f"Rendered {tbd}")

    def draw_items(self, can, field_db, draw_coordinates = False, font_scale = 1.0, output_key = False):

        #font_name = "DejaVu"
        font_name = "ComicSans"
        font_size = 20 * font_scale

        #pdfmetrics.registerFont(TTFont(font_name, 'DejaVuSans.ttf'))
        pdfmetrics.registerFont(
                TTFont(font_name, "/mnt/c/Windows/Fonts/comic.ttf"))
        can.setFont(font_name, font_size)

        #can.setFillColor(colors.red)
        #can.setFillColor(colors.HexColor('#FFA500'))
        #can.setStrokeColor(colors.yellow)
        #can.setFillColor(colors.blue)

        for k, field_info in field_db.items():

            # new label indent sub1
            modifiers = self.get_val_from_dict(field_info, "modifier", "")

            font_size = float(self.get_val_from_dict(field_info, "font_size", 24)) * font_scale

            val = self.get_val_from_dict(field_info, "value", "")

            if len(val.strip()) == 0:
                print(f"Skipping {k}, val is blank")
                continue

            if output_key:
                val = k

            #import pdb; pdb.set_trace()
            #if val == "":
            #    print(f"{k} has no value")
            what = ""
            try:

                if "slot" in modifiers and len(val) > 0 and not output_key:
                    what = f" converting {val} to int?"
                    val = str(val) + " " * 16 + "☐" * int(val)
                    what = ""

                if "indent" in modifiers:
                    val = " " * 4 + str(val) 

                if "sub1" in modifiers:
                    font_size = font_size - 2
                    val = " " * 4 + str(val)

                # don't know why we half it here
                font_size = font_size * .5 * font_scale
                factor = 19.1
                
                what = f"Converting {field_info['xpos']} to float"
                xa = float(field_info["xpos"]) * factor
                fudge = 5
                what = f"Converting {field_info['ypos']} to float"
                ya = 792 - float(field_info["ypos"]) * factor - fudge
                what = ""

                if isinstance(val, str) and len(val.strip()) > 0:
                    print(f"{xa:5.2f},{ya:5.2f}:{k} {val}")
                can.setFont(font_name, font_size)
                if draw_coordinates:
                    val = f"({field_info['xpos']}, {field_info['ypos']}): {val}"

                background_info = self.check_for_modifier("background", modifiers)
                if background_info is not None:
                    '''
                    from reportlab.pdfbase import pdfmetrics

                    face = pdfmetrics.getFont(font).face
                    ascent = face.ascent * size / 1000.0
                    descent = face.descent * size / 1000.0
                    height = ascent - descent
                    '''

                    width = stringWidth(val, font_name, font_size)
                    if len(background_info) > 0:
                        can.setFillColor(self.parse_color(background_info[0], colors.yellow))
                    else:
                        can.setFillColorRGB(1, 1, 0)
                    can.rect(xa - 2, ya - 2, width, font_size, fill=1, stroke = 0)

                can.setStrokeColor(colors.yellow)
                can.setFillColor(colors.navy)
                # todo replace this with routine 
                # can.drawString(xa, ya, val + "___")
                self.draw_string_with_boxes(can, xa, ya, val, font_name, font_size)
            except Exception as e:
                print(f"**** Error {e} with {k}:{field_info}: {what}")

        self.draw_footer(can, f"{datetime.now():%Y-%m-%d %H:%M}")
        can.save()
    
    def draw_string_with_boxes(self, canv, x, y, text, font_name, font_size):
        cursor_x = x
        char_width = font_size * 0.6  # Approximation for character spacing
        box_size = font_size * 0.8    # Size of the square box
        parts = text.split('☐')
        canv.setStrokeColor(colors.navy)
        canv.setLineWidth(0.5)

        if len(text.strip()) == 0:
            return

        for part in parts:
            if len(part)>0:
                canv.drawString(cursor_x, y, part)
                cursor_x += canv.stringWidth(part, font_name, font_size)
            else:
                cursor_x += 2
                canv.rect(cursor_x, y, box_size, box_size, stroke=1, fill=0)
                cursor_x += box_size

    def draw_it(self, data, input_pdf_file, output_pdf_file, field_hints = True, font_scale = 1.0, output_key = False):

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
                self.draw_items(can, page_data, field_hints, font_scale, output_key)

                packet.seek(0)
                overlay_pdf = PdfReader(packet)

                p.merge_page(overlay_pdf.pages[0])
            # keep original pages too 
            output_pdf.add_page(p)

        # Write the output PDF
        with open(output_pdf_file, "wb") as f_out:
            output_pdf.write(f_out)


if __name__ == "__main__":

    input_file = sys.argv[1] #"zv4.1.csv"
    input_base_file = "char_sheet.pdf"

    # crude and rude
    output_file = input_file[0:-4] + "_char_sheet.pdf"

    pdf = Write_to_PDF()
    pdf.test_check_for_modifier()

    data = pdf.read_csv(input_file)

    pdf.draw_it(data, input_base_file, output_file, field_hints = False)
    
    output_file = input_file[0:-4] + "_char_sheet-debug.pdf"
    pdf.draw_it(data, input_base_file, output_file, field_hints = True, font_scale = 0.75, output_key = True)

    #add_text_to_page("char_sheet.pdf", "test_output.pdf", "Hello", 10, 20)
