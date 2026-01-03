WARNING this is a copilot auto generated ReadMe and has errors!!!!
code needs some heavy cleanup too, most of it was written on the fly so it's very inconsistant and has lots of place holders
to do
- clean up code
- add method to draw background on text
- update the read me
  - show modifiers
  - actual column names used
  - actual dependencies
  - clean up read me

# draw_on_pdf

A lightweight Python utility that draws text or shapes onto an existing PDF using parameters supplied from a CSV/ODS input file. Designed for simple form‑filling, annotation, stamping, or batch‑processing workflows.

🚀 Features
- Draw text onto any existing PDF at specified coordinates

- Supports batch operations via CSV or ODS input

- Converts .ods spreadsheets to .csv automatically

- Simple shell wrapper (do_it.sh) for end‑to‑end execution

- Minimal dependencies and easy to extend

# 📁 Repository Structure
```
Code
draw_on_pdf/
├── draw_on_pdf.py      # Core PDF‑drawing logic
├── ods_to_csv.py       # Converts ODS → CSV for batch input
└── do_it.sh            # Example shell script to run the workflow
```
# 📦 Installation
## Requirements
- Python 3.8+

- reportlab

- PyPDF2 or similar PDF manipulation library (depending on your implementation)

- pandas + odfpy (if using ODS input)

Install dependencies:
```
bash
pip install -r requirements.txt
```
(If you don’t have a requirements file yet, I can generate one based on your imports.)

# 📝 Usage
1. Prepare your input file
Your CSV/ODS should contain rows describing what to draw.
A typical CSV might look like:
```
Code
page,x,y,text,font,size
0,100,200,"Hello World","Helvetica",12
0,150,250,"Another line","Times-Roman",10
```

2. Run the script
Using Python directly
bash
python draw_on_pdf.py input.pdf params.csv output.pdf
Using the helper script
bash
./do_it.sh input.pdf params.ods output.pdf
The shell script will:

Convert .ods → .csv

Call draw_on_pdf.py

Produce the final annotated PDF

🧩 How It Works
The script loads your base PDF.

For each row in the CSV/ODS file:

It reads the page number, coordinates, text, and formatting.

It draws the text onto a temporary canvas.

The canvas is merged back into the original PDF.

The final PDF is written to disk.

This approach ensures:

Clean layering

Precise positioning

No modification to the original PDF structure

🛠️ Extending the Tool
You can easily add support for:

Drawing rectangles, lines, or images

Custom fonts

Dynamic text wrapping

Conditional logic (e.g., only draw if field is non‑empty)

If you want, I can help you implement any of these.

🧪 Example
bash
python draw_on_pdf.py form.pdf fields.csv filled_form.pdf
Output:

filled_form.pdf with all text drawn at the specified coordinates.

🤝 Contributing
Pull requests are welcome!
If you have ideas for improvements — especially around input formats or PDF rendering — feel free to open an issue.

📄 License
MIT License (or whichever you prefer — I can generate one.)
