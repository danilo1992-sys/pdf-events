from pydantic import BaseModel, field_validator
from fpdf import FPDF
from io import BytesIO


class TimelineItem(BaseModel):
    hora: str = ""
    actividad: str = ""

    @field_validator("hora", mode="before")
    @classmethod
    def format_hora(cls, v: str) -> str:
        v = str(v).strip() if v else ""
        if not v:
            return ""
        if "." in v:
            h, frac = v.split(".", 1)
            m = int(float(f"0.{frac}") * 60)
            return f"{int(h):02d}:{m:02d}"
        parts = v.split(":")
        if len(parts) == 1:
            return f"{int(parts[0]):02d}:00"
        h, m = int(parts[0]), int(parts[1])
        return f"{h:02d}:{m:02d}"


class PlaylistItem(BaseModel):
    titulo: str = ""
    artista: str = ""


class EventRequest(BaseModel):
    id: str
    nombre: str
    fecha: str
    direccion: str
    descripcion: str = ""
    actividades: list[TimelineItem] = []
    playlist: list[PlaylistItem] = []
    anotaciones: list[TimelineItem] = []


class EventsPDF(FPDF):
    event_name: str = ""

    def header(self):
        self.set_font("Helvetica", "B", 20)
        self.set_text_color(29, 185, 84)
        self.cell(0, 12, self.event_name, new_x="LMARGIN", new_y="NEXT", align="C")
        self.ln(4)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(128)
        self.cell(0, 10, f"Pagina {self.page_no()}", align="C")


def generate_pdf(evento: EventRequest) -> BytesIO:
    pdf = EventsPDF()
    pdf.event_name = evento.nombre
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=20)

    fields = [
        ("Nombre", evento.nombre),
        ("Fecha", evento.fecha),
        ("Direccion", evento.direccion),
    ]

    if evento.descripcion:
        fields.append(("Descripcion", evento.descripcion))

    for label, value in fields:
        pdf.set_font("Helvetica", "B", 12)
        pdf.set_text_color(29, 185, 84)
        pdf.cell(40, 8, f"{label}:", new_x="END")
        pdf.set_font("Helvetica", "", 12)
        pdf.set_text_color(50, 50, 50)
        pdf.cell(0, 8, value, new_x="LMARGIN", new_y="NEXT")

    if evento.actividades:
        pdf.ln(8)
        pdf.set_font("Helvetica", "B", 14)
        pdf.set_text_color(29, 185, 84)
        pdf.cell(0, 10, "Agenda", new_x="LMARGIN", new_y="NEXT")
        pdf.set_draw_color(29, 185, 84)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(4)

        for act in evento.actividades:
            pdf.set_font("Helvetica", "B", 11)
            pdf.set_text_color(29, 185, 84)
            hora = act.hora if act.hora else "Sin hora"
            pdf.cell(25, 7, hora, new_x="END")
            pdf.set_font("Helvetica", "", 11)
            pdf.set_text_color(50, 50, 50)
            pdf.cell(0, 7, act.actividad, new_x="LMARGIN", new_y="NEXT")

    if evento.playlist:
        pdf.ln(8)
        pdf.set_font("Helvetica", "B", 14)
        pdf.set_text_color(29, 185, 84)
        pdf.cell(0, 10, "Playlist", new_x="LMARGIN", new_y="NEXT")
        pdf.set_draw_color(29, 185, 84)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(4)

        for i, song in enumerate(evento.playlist, 1):
            pdf.set_font("Helvetica", "B", 11)
            pdf.set_text_color(50, 50, 50)
            pdf.cell(8, 7, f"{i}.", new_x="END")
            pdf.set_font("Helvetica", "", 11)
            pdf.cell(
                0, 7, f"{song.titulo} - {song.artista}", new_x="LMARGIN", new_y="NEXT"
            )

    if evento.anotaciones:
        pdf.ln(8)
        pdf.set_font("Helvetica", "B", 14)
        pdf.set_text_color(29, 185, 84)
        pdf.cell(0, 10, "Actividades", new_x="LMARGIN", new_y="NEXT")
        pdf.set_draw_color(29, 185, 84)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(4)

        for act in evento.anotaciones:
            pdf.set_font("Helvetica", "B", 11)
            pdf.set_text_color(29, 185, 84)
            hora = act.hora if act.hora else "Sin hora"
            pdf.cell(25, 7, hora, new_x="END")
            pdf.set_font("Helvetica", "", 11)
            pdf.set_text_color(50, 50, 50)
            pdf.cell(0, 7, act.actividad, new_x="LMARGIN", new_y="NEXT")

    buf = BytesIO()
    pdf.output(buf)
    buf.seek(0)
    return buf
