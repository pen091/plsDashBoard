#from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from .models import Meeting

# View the meeting in a beautiful web page
def meeting_detail(request, pk):
    meeting = get_object_or_404(Meeting, pk=pk)
    return render(request, 'meeting/meeting_detail.html', {'meeting': meeting})

# Generate the PDF download
def download_meeting_pdf(request, pk):
    meeting = get_object_or_404(Meeting, pk=pk)
    template_path = 'meeting/meeting_pdf_template.html'
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{meeting.title}.pdf"'

    template = get_template(template_path)
    html = template.render({'meeting': meeting})

    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse('We encountered an error generating the PDF')
    return response
