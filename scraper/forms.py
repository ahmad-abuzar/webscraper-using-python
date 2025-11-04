from django import forms

SCRAPE_CHOICES = [
    ('h1', 'Headings (h1)'),
    ('p', 'Paragraphs (p)'),
    ('a', 'Links (a)'),
    ('img', 'Images (img src)'),
    ('meta', 'Meta Tags (name & content)'),
]

class URLForm(forms.Form):
    url = forms.URLField(label="Website URL", widget=forms.URLInput(attrs={'class': 'form-control'}))
    element = forms.ChoiceField(choices=SCRAPE_CHOICES, widget=forms.Select(attrs={'class': 'form-control'}))
