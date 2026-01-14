from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from rest_framework.decorators import action
from rest_framework.response import Response
from django.http import HttpResponse

from .models import ReporteTecnico
from .serializers import ReporteTecnicoSerializer

from reportlab.lib.pagesizes import LETTER
from reportlab.pdfgen import canvas

from openpyxl import Workbook
from openpyxl.styles import Font, Alignment

from reportlab.lib.colors import HexColor


class ReporteTecnicoViewSet(viewsets.ModelViewSet):
    serializer_class = ReporteTecnicoSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        queryset = ReporteTecnico.objects.all()
        usuario_id = self.request.query_params.get("usuario_id")

        if usuario_id:
            queryset = queryset.filter(usuario_id=usuario_id)

        return queryset

    # ==========================
    # 📄 EXPORTAR PDF
    # ==========================
    @action(detail=True, methods=["get"])
    def pdf(self, request, pk=None):
        reporte = self.get_object()

        response = HttpResponse(content_type="application/pdf")
        response["Content-Disposition"] = f'attachment; filename="reporte_{reporte.codigo}.pdf"'

        p = canvas.Canvas(response, pagesize=LETTER)
        width, height = LETTER

        # 🎨 COLORES
        azul = HexColor("#1e3a8a")
        gris = HexColor("#6b7280")
        fondo = HexColor("#f8fafc")

        # =========================
        # HEADER
        # =========================
        p.setFillColor(azul)
        p.rect(0, height - 90, width, 90, fill=1)

        p.setFillColorRGB(1, 1, 1)
        p.setFont("Helvetica-Bold", 22)
        p.drawString(40, height - 55, "REPORTE TÉCNICO")

        p.setFont("Helvetica", 12)
        p.drawString(40, height - 75, f"Código: {reporte.codigo}")

        # =========================
        # CUERPO
        # =========================
        y = height - 130

        p.setFillColorRGB(0, 0, 0)
        p.setFont("Helvetica-Bold", 14)
        p.drawString(40, y, "📋 Información General")
        y -= 10

        p.setStrokeColor(gris)
        p.line(40, y, width - 40, y)
        y -= 25

        p.setFont("Helvetica", 11)
        datos = [
            ("Nombre", reporte.nombre),
            ("Tipo", reporte.tipo),
            ("Estado", reporte.get_estado_display()),
            ("Fecha", reporte.fecha_creacion.strftime("%d/%m/%Y")),
        ]

        for label, value in datos:
            p.drawString(40, y, f"{label}:")
            p.drawString(140, y, str(value))
            y -= 20

        # =========================
        # DESCRIPCIÓN
        # =========================
        y -= 10
        p.setFont("Helvetica-Bold", 14)
        p.drawString(40, y, "📝 Descripción")
        y -= 10
        p.line(40, y, width - 40, y)
        y -= 15

        # Caja de descripción
        caja_altura = 140
        p.setFillColor(fondo)
        p.rect(40, y - caja_altura + 10, width - 80, caja_altura, fill=1, stroke=0)

        p.setFillColorRGB(0, 0, 0)
        p.setFont("Helvetica", 11)

        text = p.beginText(50, y)
        for line in reporte.descripcion.split("\n"):
            text.textLine(line)
        p.drawText(text)

        # =========================
        # FOOTER CENTRADO
        # =========================
        footer_text = "Generado automáticamente por el sistema"
        if reporte.usuario:
            nombre_completo = f"{reporte.usuario.nombre} {reporte.usuario.apellido}"
            footer_text = f"Generado por {nombre_completo}"

        p.setFont("Helvetica-Bold", 12)
        p.setFillColorRGB(0, 0, 0)
        footer_x = width / 2
        p.drawCentredString(footer_x, 30, footer_text)

        p.showPage()
        p.save()

        return response


    # ==========================
    # 📊 EXPORTAR EXCEL
    # ==========================
    @action(detail=True, methods=["get"])
    def excel(self, request, pk=None):
        reporte = self.get_object()

        wb = Workbook()
        ws = wb.active
        ws.title = "Reporte Técnico"

        headers = ["Campo", "Valor"]
        ws.append(headers)

        for cell in ws[1]:
            cell.font = Font(bold=True)
            cell.alignment = Alignment(horizontal="center")

        data = [
            ("Código", reporte.codigo),
            ("Nombre", reporte.nombre),
            ("Tipo", reporte.tipo),
            ("Estado", reporte.get_estado_display()),
            ("Descripción", reporte.descripcion),
            ("Usuario", str(reporte.usuario)),
            ("Fecha", reporte.fecha_creacion.strftime("%d/%m/%Y")),
        ]

        for row in data:
            ws.append(row)

        ws.column_dimensions["A"].width = 20
        ws.column_dimensions["B"].width = 50

        response = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        response["Content-Disposition"] = (
            f'attachment; filename="reporte_{reporte.codigo}.xlsx"'
        )

        wb.save(response)
        return response
