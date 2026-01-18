from fpdf import FPDF

name = input("Name: ")

pdf = FPDF(orientation="P")
pdf.add_page()

pdf.set_font("Times", "B", 36)
pdf.set_text_color(0,0,0,)
pdf.cell(0, 40, "CS50 Shirtificate",align="C")

pdf.image("shirtificate.png", x=10, y=60, w=190)
pdf.set_text_color(0,0,0)
pdf.set_xy(0, 140)
pdf.cell(210, 0, f"{name} took CS50", align="C")

pdf.output("shirtificate.pdf")


