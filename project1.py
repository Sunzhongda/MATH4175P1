from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.units import inch


OUTPUT_PDF = "output.pdf"
STUDENT_NAMES = [
    "Ben Huynh",
    "Alex Samadi",
    "Zhongda Sun",
    "Ria Rathi"
]

PAIRS = [
    (768336, 78192),
    (494752, 296864),
    (17601969, 2364768),
]
def division_algorithm(a, b):
    # Initialize variables for Extended Euclidean Algorithm
    p1, p2 = a, b
    u3, v3 = a, b
    u1, u2 = 1, 0
    v1, v2 = 0, 1

    # Initialize table for pdf output
    rows = []
    step = 0

    # Row 0: initial state (no q, r yet)
    rows.append((step, u1, v1, u2, v2, u3, v3, "", ""))

    # Main loop of the Extended Euclidean Algorithm
    while v3 != 0:
        q = u3 // v3
        r = u3 % v3

        step += 1

        # Record the division step (state before update, with q and r)
        rows.append((step, u1, v1, u2, v2, u3, v3, q, r))

        # Update
        u1, u2, u3, v1, v2, v3 = (
            v1, v2, v3,
            u1 - q * v1, u2 - q * v2, r
        )

    # Record final state after loop ends (this is where v3 == 0)
    step += 1
    rows.append((step, u1, v1, u2, v2, u3, v3, "", ""))

    print(f"{u1}*{p1} + {u2}*{p2} = {u3}")
    return u3, u1, u2, rows




def write_pdf():
    # LANDSCAPE so the full row fits
    c = canvas.Canvas(OUTPUT_PDF, pagesize=landscape(letter))
    page_w, page_h = landscape(letter)

    # Slightly smaller margins to gain width
    left = 0.5 * inch
    top = 0.5 * inch
    bottom = 0.5 * inch
    line_h = 10  # a bit tighter

    x = left
    y = page_h - top

    def new_page():
        nonlocal y
        c.showPage()
        c.setFont("Courier", 8)  # re-apply font after page break
        y = page_h - top

    # Title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(x, y, "Division Algorithm Tables (Extended Euclidean Algorithm)")
    y -= 22

    c.setFont("Helvetica", 11)
    c.drawString(x, y, "Student Names: " + ", ".join(STUDENT_NAMES))
    y -= 20

    # Use smaller monospaced font so all columns fit
    c.setFont("Courier", 8)

    for index, (a, b) in enumerate(PAIRS, start=1):

        gcd_val, x_val, y_val, rows = division_algorithm(a, b)

        if y < bottom + 6 * line_h:
            new_page()

        c.setFont("Helvetica-Bold", 12)
        c.drawString(x, y, f"Problem {index}:  a = {a},  b = {b}")
        y -= 16
        c.setFont("Courier", 8)

        # Keep your same columns, just ensure they fit in landscape
        header = (
            f"{'step':>6}{'u1':>8}{'v1':>10}"
            f"{'u2':>14}{'v2':>14}"
            f"{'u3':>14}{'v3':>14}"
            f"{'q':>14}{'r':>14}"
        )
        c.drawString(x, y, header)
        y -= line_h

        for row in rows:
            line = (
                f"{row[0]:>6}{str(row[1]):>8}{str(row[2]):>10}"
                f"{row[3]:>14}{row[4]:>14}"
                f"{row[5]:>14}{row[6]:>14}"
                f"{row[7]:>14}{row[8]:>14}"
            )
            if y < bottom + line_h:
                new_page()
            c.drawString(x, y, line)
            y -= line_h

        y -= 6
        c.drawString(x, y, f"gcd(a, b) = {gcd_val}")
        y -= line_h
        c.drawString(x, y, f"x = {x_val},   y = {y_val}")
        y -= line_h
        c.drawString(x, y, f"Linear combination: {x_val}*{a} + {y_val}*{b} = {gcd_val}")
        y -= 2 * line_h

    c.save()
    print("PDF saved as:", OUTPUT_PDF)


# def main():
#     a = int(input("Enter first number: "))
#     b = int(input("Enter second number: "))
#     gcd_value, x, y = division_algorithm(a, b)
#     print("\nResults:")
#     print("gcd =", gcd_value)
#     print("x =", x)
#     print("y =", y)

if __name__ == "__main__":
    write_pdf()