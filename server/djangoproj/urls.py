from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.conf.urls.static import static
from django.conf import settings
from django.http import Http404
from django.views.static import serve as static_serve
import os

# build_dir holds the built create-react-app output, which references
# /favicon.ico, /logo192.png, /manifest.json, /robots.txt at the site root.
BUILD_DIR = os.path.join(settings.BASE_DIR, 'frontend', 'build')
ROOT_ASSETS = [
    'favicon.ico', 'logo192.png', 'logo512.png', 'manifest.json', 'robots.txt',
]


def root_build_asset(request, asset):
    build_root = os.path.realpath(BUILD_DIR)
    target = os.path.realpath(os.path.join(build_root, asset))
    if os.path.commonpath([target, build_root]) != build_root:
        raise Http404("Not found")
    return static_serve(
        request,
        os.path.relpath(target, build_root),
        document_root=build_root,
    )


urlpatterns = [
    path('admin/', admin.site.urls),
    path('djangoapp/', include('djangoapp.urls')),
    path('', TemplateView.as_view(template_name="Home.html")),
    path('about/', TemplateView.as_view(template_name="About.html")),
    path('contact/', TemplateView.as_view(template_name="Contact.html")),
    path('login/', TemplateView.as_view(template_name="index.html")),
    path('register/', TemplateView.as_view(template_name="index.html")),
    path('dealers/', TemplateView.as_view(template_name="index.html")),
    path('dealer/<int:dealer_id>', TemplateView.as_view(template_name="index.html")),
    path('postreview/<int:dealer_id>', TemplateView.as_view(template_name="index.html")),
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Serve the build assets referenced at the site root by index.html.
for _asset in ROOT_ASSETS:
    urlpatterns.append(path(_asset, root_build_asset, {'asset': _asset}))