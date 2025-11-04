from django.shortcuts import render
import csv
from django.http import HttpResponse
from .forms import URLForm
from .utils import scrape_website

def scrape_view(request):
    form = URLForm()
    result = None

    if request.method == 'POST':
        form = URLForm(request.POST)
        if form.is_valid():
            url = form.cleaned_data['url']
            element = form.cleaned_data['element']
            result = scrape_website(url, element)

            # If user requested a CSV download
            if 'download' in request.POST:
                if result.get('data'):
                    response = HttpResponse(content_type='text/csv')
                    response['Content-Disposition'] = 'attachment; filename="scraped_data.csv"'

                    writer = csv.writer(response)
                    writer.writerow([f"{element.upper()} Data"])
                    for row in result['data']:
                        writer.writerow([row])
                    return response

    return render(request, 'index.html', {'form': form, 'result': result})
