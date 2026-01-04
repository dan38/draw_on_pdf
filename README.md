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

A lightweight Python utility that draws text or shapes onto an existing PDF using parameters supplied from a CSV/ODS input file. Designed for simple form-filling, annotation, stamping, or batch-processing workflows.

---

## 🚀 Features

- Coordinate-based drawing onto existing PDFs
- Batch operations via CSV or ODS input
- Automatic ODS → CSV conversion
- Example shell wrapper (do_it.sh)
- Minimal, extensible codebase

---

## 📁 Repository structure

    draw_on_pdf/
    ├── draw_on_pdf.py      # Core PDF drawing logic
    ├── ods_to_csv.py       # Converts ODS → CSV for batch input
    └── do_it.sh            # Example shell script to run the workflow

---

## 📦 Installation

### Requirements

- Python 3.8+
- reportlab
- PyPDF2
- pandas + odfpy (for ODS support)

Install dependencies:

    pip install -r requirements.txt

---

## 📝 Usage

### 1. Prepare your input file

Example CSV:

    page,x,y,text,font,size
    0,100,200,"Hello World","Helvetica",12
    0,150,250,"Another line","Times-Roman",10

### 2. Run the script directly

    python draw_on_pdf.py input.pdf params.csv output.pdf

### 3. Using the helper script

    ./do_it.sh input.pdf params.ods output.pdf

---

## 🧩 How it works

1. Load the base PDF.
2. Parse CSV/ODS rows.
3. Draw text onto a temporary canvas.
4. Merge the canvas with the original PDF.
5. Output the final annotated PDF.

---

## 🔧 Extending the tool

- Draw shapes (rectangles, lines)
- Insert images (logos, stamps)
- Custom fonts
- Text wrapping
- Conditional logic
- Templates

---

## 🧪 Example

    python draw_on_pdf.py form.pdf fields.csv filled_form.pdf

---

## 🤝 Contributing

Pull requests are welcome.

---

## 📄 License

MIT License (or your preferred license)
