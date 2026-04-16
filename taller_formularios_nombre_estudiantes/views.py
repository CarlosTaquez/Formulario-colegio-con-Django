from django.http import HttpResponse
from django.shortcuts import render


FAVICON_SVG = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <defs>
    <linearGradient id="g" x1="0" x2="1" y1="0" y2="1">
      <stop offset="0%" stop-color="#c1e8ff"/>
      <stop offset="55%" stop-color="#5483b3"/>
      <stop offset="100%" stop-color="#021024"/>
    </linearGradient>
  </defs>
  <rect width="64" height="64" rx="18" fill="url(#g)"/>
  <path d="M20 44V20h14c7 0 12 4 12 11s-5 13-12 13H20zm9-7h5c3.4 0 5.6-2.2 5.6-6 0-3.5-2.2-5.5-5.6-5.5h-5V37z" fill="#eef8ff"/>
</svg>
""".strip()


def home(request):
    return render(request, 'home.html')


def favicon(request):
    return HttpResponse(FAVICON_SVG, content_type='image/svg+xml')
