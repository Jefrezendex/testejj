from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import io

def linha(pdf,x,y):
    pdf.setDash(3,3)
    pdf.line(x,y,x+520,y)
    pdf.setDash()

def bloco_cava(pdf,x,y,ctr,data,placa,origem,endereco):
    pdf.setFont("Helvetica",9)
    pdf.drawString(x,y,"AMLURB")
    pdf.drawString(x,y-12,"Solicitação de baixa de CTR")
    pdf.drawString(x,y-25,"Empresa: LANDAPP TECHNOLOGY LTDA.")
    pdf.drawString(x,y-38,f"Origem: {origem}")
    pdf.drawString(x,y-50,endereco)
    pdf.drawString(x,y-70,f"Nº da CTR: {ctr}")
    pdf.drawString(x+150,y-70,f"Data: {data}")
    pdf.drawString(x+300,y-70,f"Placa do Caminhão: {placa}")
    linha(pdf,x,y-85)

def bloco_imbulix(pdf,x,y,ctr,data,placa):
    pdf.setFont("Helvetica",9)
    pdf.drawString(x,y,"AMLURB")
    pdf.drawString(x,y-12,"Solicitação de baixa de CTR")
    pdf.drawString(x,y-25,"Empresa: LANDAPP TECHNOLOGY LTDA.")
    pdf.drawString(x,y-45,f"Nº da CTR: {ctr}")
    pdf.drawString(x+150,y-45,f"Data: {data}")
    pdf.drawString(x+300,y-45,f"Placa: {placa}")
    linha(pdf,x,y-60)

def gerar_pdf(modo,origem,endereco,ctrs,placa,data):
    buffer=io.BytesIO()
    pdf=canvas.Canvas(buffer,pagesize=A4)
    w,h=A4
    x=40
    y=h-40
    for ctr in ctrs:
        if modo=="cava":
            bloco_cava(pdf,x,y,ctr,data,placa,origem,endereco)
        else:
            bloco_imbulix(pdf,x,y,ctr,data,placa)
        y-=110
        if y<80:
            pdf.showPage()
            y=h-40
    pdf.save()
    buffer.seek(0)
    return buffer
