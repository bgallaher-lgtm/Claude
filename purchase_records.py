# Builds BW_RAM_Purchase_Records.pdf (one buyer-prepared record per purchase date + summary).
# To add a purchase, append an entry to `data` and run: python purchase_records.py
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
ss=getSampleStyleSheet()
H=ParagraphStyle("h",parent=ss["Title"],fontName="Helvetica-Bold",fontSize=20,alignment=0,spaceAfter=2)
S=ParagraphStyle("s",parent=ss["Normal"],fontName="Helvetica",fontSize=9,textColor=colors.HexColor("#555555"))
N=ParagraphStyle("n",parent=ss["Normal"],fontName="Helvetica",fontSize=10,leading=14)
G=colors.HexColor("#D9D9D9")
BUYER="Gallaher Computers"; PAYMENT="Cash"
data=[("PR-2026-001","October 15, 2026",[("Regular RAM",5,70.00,350.00)],None),
 ("PR-2026-002","October 17, 2026",[("Mixed RAM (regular + server/gaming w/ heat spreaders)",10,61.75,617.50)],
  "The yard did not itemize regular vs. server/gaming weight for this purchase. The price per pound shown is the blended rate ($617.50 / 10 lbs)."),
 ("PR-2026-003","October 23, 2026",[("Regular RAM (approx. weight)",3,70.00,210.00),("Server/Gaming RAM (heat spreaders)",14.1,50.00,705.00)],
  "Regular RAM weight was approximate (~3 lbs). Server/gaming weight is calculated from the amount paid: ($915.00 - $210.00) / $50.00 = 14.1 lbs."),
 ("PR-2026-004","October 30, 2026",[("Regular RAM",17,70.00,1190.00),("Server/Gaming RAM (heat spreaders)",29,50.00,1450.00)],None),
 ("PR-2026-005","November 4, 2026",[("Regular RAM",2,70.00,140.00)],None),
 ("PR-2026-006","November 10, 2026",[("Regular RAM",40,70.00,2800.00),("Gaming RAM (heat spreaders)",10,50.00,500.00)],None),
 ("PR-2026-007","November 20, 2026",[("Regular RAM",50,70.00,3500.00)],None),
 ("PR-2026-008","November 19, 2026",[("Regular RAM",10,70.00,700.00)],
  "Logged after PR-2026-007, so it carries the later record number. A pound-for-pound trade made the same day involved no cash and is not shown."),
 ("PR-2026-009","December 29, 2026",[("Regular RAM",35,70.00,2450.00)],None)]
foot="This is a purchase record prepared by the buyer from their own purchase log. It was not issued by the seller."
def money(v): return f"${v:,.2f}"
def lbs(v): return f"{v:g}"
story=[]
def page(num,dt,items,note):
    story.append(Paragraph("PURCHASE RECORD",H))
    story.append(Paragraph(foot,S)); story.append(Spacer(1,14))
    info=Table([["Record #:",num,"Seller:","B&W Scrap Yard"],
                ["Date:",dt,"Buyer:",BUYER],
                ["Payment:",PAYMENT,"Receipt #:","______________"]],
               colWidths=[0.9*inch,1.9*inch,0.9*inch,2.8*inch])
    info.setStyle(TableStyle([("FONT",(0,0),(-1,-1),"Helvetica",10),("FONT",(0,0),(0,-1),"Helvetica-Bold",10),
        ("FONT",(2,0),(2,-1),"Helvetica-Bold",10),("BOTTOMPADDING",(0,0),(-1,-1),6)]))
    story.append(info); story.append(Spacer(1,18))
    rows=[["Description","Weight (lbs)","Rate ($/lb)","Amount"]]
    for d,w,r,a in items: rows.append([Paragraph(d,N),lbs(w),money(r),money(a)])
    rows.append(["TOTAL",lbs(sum(i[1] for i in items)),"",money(sum(i[3] for i in items))])
    t=Table(rows,colWidths=[3.3*inch,1.1*inch,1.0*inch,1.1*inch])
    t.setStyle(TableStyle([("FONT",(0,0),(-1,-1),"Helvetica",10),("FONT",(0,0),(-1,0),"Helvetica-Bold",10),
        ("BACKGROUND",(0,0),(-1,0),G),("FONT",(0,-1),(-1,-1),"Helvetica-Bold",11),
        ("LINEABOVE",(0,-1),(-1,-1),1,colors.black),("ALIGN",(1,0),(-1,-1),"RIGHT"),
        ("VALIGN",(0,0),(-1,-1),"MIDDLE"),("GRID",(0,0),(-1,-2),0.25,colors.HexColor("#BBBBBB")),
        ("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6)]))
    story.append(t)
    if note: story.append(Spacer(1,12)); story.append(Paragraph("<b>Note:</b> "+note,N))
    story.append(PageBreak())
for d in data: page(*d)
story.append(Paragraph("PURCHASE SUMMARY",H)); story.append(Paragraph(foot,S)); story.append(Spacer(1,14))
rows=[["Record #","Date","Weight (lbs)","Amount"]]
for num,dt,items,_ in data: rows.append([num,dt,lbs(sum(i[1] for i in items)),money(sum(i[3] for i in items))])
rows.append(["TOTAL","",lbs(round(sum(sum(i[1] for i in d[2]) for d in data),3)),money(sum(sum(i[3] for i in d[2]) for d in data))])
t=Table(rows,colWidths=[1.5*inch,2.2*inch,1.3*inch,1.5*inch])
t.setStyle(TableStyle([("FONT",(0,0),(-1,-1),"Helvetica",10),("FONT",(0,0),(-1,0),"Helvetica-Bold",10),
    ("BACKGROUND",(0,0),(-1,0),G),("FONT",(0,-1),(-1,-1),"Helvetica-Bold",11),("LINEABOVE",(0,-1),(-1,-1),1,colors.black),
    ("ALIGN",(2,0),(-1,-1),"RIGHT"),("GRID",(0,0),(-1,-2),0.25,colors.HexColor("#BBBBBB")),
    ("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6)]))
story.append(t)
SimpleDocTemplate("BW_RAM_Purchase_Records.pdf",pagesize=letter,leftMargin=inch,rightMargin=inch,topMargin=inch,bottomMargin=inch,
    title="RAM Purchase Records").build(story)
